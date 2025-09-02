#!/usr/bin/env python3
"""
Large-Scale SWIFT Message Generator
Generates thousands of PACS.008 and corresponding PACS.002 messages efficiently
"""

import subprocess
import json
import os
import random
import time
import argparse
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

# Extended sample data for variety
DEBTORS = [
    {"name": "TechCorp Solutions GmbH", "bic": "DEUTDEFF", "iban": "DE89370400440532013000", "street": "Alexanderplatz 1", "city": "Berlin", "postcode": "10178", "country": "DE"},
    {"name": "Alpine Industries AG", "bic": "RBOSGGSX", "iban": "CH9300762011623852957", "street": "Bahnhofstrasse 45", "city": "Zurich", "postcode": "8001", "country": "CH"},
    {"name": "Nordic Manufacturing AS", "bic": "DNBANOKKXXX", "iban": "NO9386011117947", "street": "Karl Johans gate 12", "city": "Oslo", "postcode": "0154", "country": "NO"},
    {"name": "Mediterranean Trading SpA", "bic": "BCITITMM", "iban": "IT60X0542811101000000123456", "street": "Via Roma 100", "city": "Milan", "postcode": "20121", "country": "IT"},
    {"name": "Atlantic Logistics Ltd", "bic": "NWBKGB2L", "iban": "GB29NWBK60161331926819", "street": "Canary Wharf 25", "city": "London", "postcode": "E14 5AB", "country": "GB"},
    {"name": "Benelux Services BV", "bic": "ABNANL2A", "iban": "NL91ABNA0417164300", "street": "Damrak 70", "city": "Amsterdam", "postcode": "1012 KT", "country": "NL"},
    {"name": "Iberian Holdings SA", "bic": "BBVAESMM", "iban": "ES9121000418450200051332", "street": "Gran Via 28", "city": "Madrid", "postcode": "28013", "country": "ES"},
    {"name": "Celtic Enterprises Ltd", "bic": "BOFIIE2D", "iban": "IE29AIBK93115212345678", "street": "O'Connell Street 42", "city": "Dublin", "postcode": "D01 F5P2", "country": "IE"},
    {"name": "Danube Commerce Kft", "bic": "OTPVHUHB", "iban": "HU42117730161111101800000000", "street": "Váci út 13-14", "city": "Budapest", "postcode": "1052", "country": "HU"},
    {"name": "Baltic Ventures OÜ", "bic": "EEUHEE2X", "iban": "EE382200221020145685", "street": "Narva mnt 7", "city": "Tallinn", "postcode": "10117", "country": "EE"},
    # Additional companies for variety
    {"name": "French Innovation SARL", "bic": "BNPAFRPP", "iban": "FR1420041010050500013M02606", "street": "Rue de la Paix 15", "city": "Paris", "postcode": "75002", "country": "FR"},
    {"name": "German Engineering GmbH", "bic": "COBADEFF", "iban": "DE12500105170648489890", "street": "Maximilianstrasse 35", "city": "Munich", "postcode": "80539", "country": "DE"},
    {"name": "Swiss Precision AG", "bic": "UBSWCHZH", "iban": "CH2108307000289537312", "street": "Bahnhofstrasse 45", "city": "Zurich", "postcode": "8001", "country": "CH"},
    {"name": "Austrian Capital Bank", "bic": "BKAUATWW", "iban": "AT611904300234573201", "street": "Ringstrasse 3", "city": "Vienna", "postcode": "1010", "country": "AT"},
    {"name": "Belgian Trade Group", "bic": "GEBABEBB", "iban": "BE68539007547034", "street": "Place Eugène Flagey 18", "city": "Brussels", "postcode": "1050", "country": "BE"},
    {"name": "Luxembourg Holdings SA", "bic": "BCEELULL", "iban": "LU280019400644750000", "street": "Avenue JF Kennedy 43", "city": "Luxembourg", "postcode": "1855", "country": "LU"},
    {"name": "Portuguese Ventures Lda", "bic": "CGDIPTPL", "iban": "PT50000201231234567890154", "street": "Avenida da Liberdade 195", "city": "Lisbon", "postcode": "1250-142", "country": "PT"},
    {"name": "Finnish Tech Oy", "bic": "NDEAFIHH", "iban": "FI2112345600000785", "street": "Aleksanterinkatu 52", "city": "Helsinki", "postcode": "00100", "country": "FI"},
    {"name": "Swedish Innovation AB", "bic": "HANDSESS", "iban": "SE4550000000058398257466", "street": "Drottninggatan 98", "city": "Stockholm", "postcode": "11136", "country": "SE"},
    {"name": "Danish Solutions ApS", "bic": "DABADKKK", "iban": "DK5000400440116243", "street": "Strøget 20", "city": "Copenhagen", "postcode": "1160", "country": "DK"}
]

CREDITORS = DEBTORS.copy()  # Same pool for creditors to increase variety

REMITTANCE_TYPES = [
    "Invoice BULK-2025-{:06d}",
    "Contract payment CT-2025-{:06d}",
    "Service fee SF-2025-{:06d}", 
    "Trade settlement TS-2025-{:06d}",
    "Intercompany transfer IC-2025-{:06d}",
    "Supplier payment SP-2025-{:06d}",
    "Professional services PS-2025-{:06d}",
    "Equipment purchase EP-2025-{:06d}",
    "Consulting fee CF-2025-{:06d}",
    "License payment LP-2025-{:06d}",
    "Software license SL-2025-{:06d}",
    "Maintenance contract MC-2025-{:06d}",
    "Insurance premium IP-2025-{:06d}",
    "Rent payment RP-2025-{:06d}",
    "Utility bill UB-2025-{:06d}",
    "Tax payment TX-2025-{:06d}",
    "Dividend payment DV-2025-{:06d}",
    "Interest payment IN-2025-{:06d}",
    "Refund transaction RF-2025-{:06d}",
    "Bonus payment BP-2025-{:06d}"
]

# Thread-safe counters
class ThreadSafeCounter:
    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()
    
    def increment(self):
        with self._lock:
            self._value += 1
            return self._value
    
    @property
    def value(self):
        return self._value

# Global counters
success_counter = ThreadSafeCounter()
error_counter = ThreadSafeCounter()

def generate_amount():
    """Generate realistic payment amounts with variety"""
    # Different amount ranges for realism
    if random.random() < 0.5:  # 50% small payments
        return random.randint(100, 10000)
    elif random.random() < 0.8:  # 30% medium payments
        return random.randint(10000, 100000)
    else:  # 20% large payments
        return random.randint(100000, 1000000)

def run_command(cmd):
    """Run shell command efficiently"""
    try:
        result = subprocess.run(
            cmd, 
            shell=True, 
            capture_output=True, 
            text=True, 
            cwd="/Users/mdaeppen/workspace/swift",
            timeout=30  # 30 second timeout per command
        )
        return result.returncode == 0, result.stdout.strip() if result.returncode == 0 else result.stderr.strip()
    except subprocess.TimeoutExpired:
        return False, "Command timeout"
    except Exception as e:
        return False, str(e)

def generate_message_pair(batch_num, total_batches):
    """Generate a single PACS.008 and corresponding PACS.002 pair"""
    try:
        # Select random debtor and creditor (ensuring they're different)
        debtor = random.choice(DEBTORS)
        creditor = random.choice([c for c in CREDITORS if c['bic'] != debtor['bic']])
        
        # Generate realistic data
        amount = generate_amount()
        remittance = random.choice(REMITTANCE_TYPES).format(batch_num)
        
        # Generate production-style message IDs
        date_prefix = datetime.now().strftime("%Y%m%d")
        msg_sequence = f"{random.randint(100, 999):03d}"
        txn_sequence = f"{random.randint(100, 999):03d}"
        
        message_id = f"{date_prefix}-{debtor['bic']}-{msg_sequence}"
        end_to_end_id = f"{date_prefix}-{debtor['bic']}-TXN-{txn_sequence}"
        
        # Generate PACS.008
        pacs008_cmd = [
            "python3 swift_message_generator.py generate-pacs008",
            f'--message-id "{message_id}"',
            f"--amount {amount:.2f}",
            "--currency EUR",
            f'--debtor-name "{debtor["name"]}"',
            f'--debtor-bic {debtor["bic"]}',
            f'--creditor-name "{creditor["name"]}"', 
            f'--creditor-bic {creditor["bic"]}',
            f'--debtor-iban {debtor["iban"]}',
            f'--creditor-iban {creditor["iban"]}',
            f'--debtor-street "{debtor["street"]}"',
            f'--debtor-city "{debtor["city"]}"',
            f'--debtor-postcode "{debtor["postcode"]}"',
            f'--creditor-street "{creditor["street"]}"',
            f'--creditor-city "{creditor["city"]}"',
            f'--creditor-postcode "{creditor["postcode"]}"',
            f'--remittance-info "{remittance}"',
            f'--output "bulk_pacs008_{batch_num:06d}.xml"'
        ]
        
        success_008, output_008 = run_command(" ".join(pacs008_cmd))
        
        if not success_008:
            error_counter.increment()
            return {
                "batch": batch_num,
                "status": "pacs008_failed",
                "error": output_008,
                "debtor": debtor['name'],
                "creditor": creditor['name']
            }
        
        # Generate corresponding PACS.002 using ID extraction
        pacs008_filename = f"bulk_pacs008_{batch_num:06d}.xml"
        pacs002_cmd = [
            "python3 swift_message_generator.py generate-pacs002",
            f'--from-pacs008 "messages/{pacs008_filename}"',
            "--transaction-status ACCP",
            f'--status-reason "Bulk payment {batch_num} processed successfully"',
            f'--instructing-agent-bic {creditor["bic"]}',
            f'--instructed-agent-bic {debtor["bic"]}',
            f'--delay-minutes "1-45"',  # Simulate 1-45 minute processing delay for bulk
            f'--output "bulk_pacs002_{batch_num:06d}.xml"'
        ]
        
        success_002, output_002 = run_command(" ".join(pacs002_cmd))
        
        if not success_002:
            error_counter.increment()
            return {
                "batch": batch_num,
                "status": "pacs002_failed", 
                "error": output_002,
                "debtor": debtor['name'],
                "creditor": creditor['name']
            }
        
        # Success
        success_counter.increment()
        
        # Progress reporting (adapt frequency based on total count)
        current_success = success_counter.value
        report_frequency = max(1, min(100, total_batches // 10))  # Report every 10% or at least every 1
        if current_success % report_frequency == 0 or current_success == total_batches:
            print(f"✅ Progress: {current_success}/{total_batches} pairs completed ({current_success/total_batches*100:.1f}%)")
        
        return {
            "batch": batch_num,
            "debtor": debtor['name'],
            "creditor": creditor['name'],
            "amount": amount,
            "message_id": message_id,
            "end_to_end_id": end_to_end_id,
            "pacs008": f"bulk_pacs008_{batch_num:06d}.xml",
            "pacs002": f"bulk_pacs002_{batch_num:06d}.xml",
            "status": "success"
        }
        
    except Exception as e:
        error_counter.increment()
        return {
            "batch": batch_num,
            "status": "exception",
            "error": str(e)
        }

def main():
    """Generate large batch of PACS.008 and PACS.002 messages"""
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Generate SWIFT PACS.008 and PACS.002 message pairs')
    parser.add_argument('--count', '-c', type=int, default=100, 
                       help='Number of message pairs to generate (default: 100)')
    parser.add_argument('--workers', '-w', type=int, default=8,
                       help='Number of parallel workers (default: 8)')
    
    args = parser.parse_args()
    
    total_pairs = args.count
    max_workers = args.workers
    
    print(f"🏦 Large-Scale SWIFT Message Generation")
    print(f"📊 Target: {total_pairs:,} PACS.008 + PACS.002 message pairs")
    print(f"⚡ Parallel workers: {max_workers}")
    print(f"📁 Output directory: ./messages/")
    print("=" * 70)
    
    start_time = time.time()
    results = []
    
    # Create batches for parallel processing
    batch_size = 50  # Process in chunks
    total_volume = 0.0
    
    try:
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            # Submit all jobs
            futures = {
                executor.submit(generate_message_pair, i, total_pairs): i 
                for i in range(1, total_pairs + 1)
            }
            
            # Process completed jobs
            for future in as_completed(futures):
                try:
                    result = future.result(timeout=60)  # 1 minute timeout per pair
                    results.append(result)
                    
                    if result['status'] == 'success':
                        total_volume += result['amount']
                    
                except Exception as e:
                    batch_num = futures[future]
                    error_counter.increment()
                    results.append({
                        "batch": batch_num,
                        "status": "timeout_or_exception",
                        "error": str(e)
                    })
    
    except KeyboardInterrupt:
        print("\n🛑 Generation interrupted by user")
        
    finally:
        # Final statistics
        end_time = time.time()
        duration = end_time - start_time
        
        successful_pairs = success_counter.value
        failed_pairs = error_counter.value
        total_processed = successful_pairs + failed_pairs
        
        print(f"\n🎉 Large-Scale Generation Complete!")
        print("=" * 70)
        print(f"✅ Successful pairs: {successful_pairs:,}")
        print(f"❌ Failed pairs: {failed_pairs:,}")
        print(f"📊 Total processed: {total_processed:,}/{total_pairs:,}")
        print(f"📈 Success rate: {successful_pairs/total_processed*100:.1f}%")
        print(f"💰 Total transaction volume: €{total_volume:,.2f}")
        print(f"⏱️  Total duration: {duration:.1f} seconds")
        print(f"🚀 Average speed: {successful_pairs*2/duration:.1f} messages/second")
        print(f"📁 Files generated: {successful_pairs*2:,} XML files")
        
        # Save comprehensive summary
        summary = {
            "generated_at": datetime.now().isoformat(),
            "generation_stats": {
                "target_pairs": total_pairs,
                "successful_pairs": successful_pairs,
                "failed_pairs": failed_pairs,
                "success_rate_percent": round(successful_pairs/total_processed*100, 2) if total_processed > 0 else 0,
                "total_transaction_volume_eur": round(total_volume, 2),
                "duration_seconds": round(duration, 1),
                "messages_per_second": round(successful_pairs*2/duration, 1) if duration > 0 else 0,
                "total_xml_files": successful_pairs * 2
            },
            "first_100_results": results[:100]  # Sample for analysis
        }
        
        with open("messages/bulk_generation_summary.json", "w") as f:
            json.dump(summary, f, indent=2)
        
        print(f"📋 Summary saved: ./messages/bulk_generation_summary.json")

if __name__ == "__main__":
    main()
