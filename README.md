# SWIFT Message Generator

A comprehensive Python-based tool for generating ISO 20022 compliant SWIFT messages, specifically designed for **PACS.008** (Financial Institution to Financial Institution Customer Credit Transfer) and **PACS.002** (Payment Status Report) message types.

## WHY - The Business Value

### Solutions to financial industry challenges related to SWIFT

**Critical: Legacy-to-MX Migration Deadline - November 2025**

SWIFT is mandating the migration from legacy MT format messages to XML-based MX (ISO 20022) messages by November 2025. Traditional MT103 and MT202 messages are being replaced by PACS.008 and PACS.002 messages. This transition requires financial institutions to completely modernize their payment infrastructure and thoroughly test new MX message flows before the deadline.

**1. Testing & Development Bottlenecks**
- Banks and financial institutions need realistic SWIFT messages for testing payment systems
- Manual creation of ISO 20022 compliant messages is time-consuming and error-prone
- Compliance testing requires thousands of varied message scenarios

**2. Regulatory Compliance**
- **TARGET2** and **CBPR+** compliance requirements are complex and constantly evolving
- XSD validation failures cause costly delays in production deployments
- Cross-border payment regulations demand precise message formatting

**3. System Integration & Training**
- Payment system integrations require extensive testing with realistic data
- Training environments need diverse message samples for comprehensive testing
- Performance testing requires bulk message generation capabilities


### Business Impact

- **Reduces Development Time**: From hours to minutes for message creation
- **Ensures Compliance**: Built-in TARGET2, CBPR+, and ISO 20022 XSD validation
- **Scales Testing**: Generate thousands of realistic messages for load testing
- **Minimizes Risk**: Validates messages before production deployment
- **Accelerates Integration**: Provides ready-to-use message samples for system testing

## WHAT - Core Capabilities

### Message Types Supported

#### PACS.008 - Customer Credit Transfer
- **Purpose**: Interbank payment instructions for customer credit transfers
- **Use Cases**: Cross-border payments, domestic transfers, commercial transactions
- **Compliance**: TARGET2 RTGS, CBPR+ routing, SEPA compatibility

#### PACS.002 - Payment Status Report  
- **Purpose**: Status updates and confirmations for payment instructions
- **Use Cases**: Payment acceptance, rejection notifications, processing updates
- **Features**: Automatic ID extraction from PACS.008, realistic processing delays

### Key Features

**Production-Ready Quality**
- ISO 20022 XSD compliant XML generation
- TARGET2 and CBPR+ routing compliance
- Production-style message IDs with BIC prefixes
- Realistic timestamp formatting (millisecond precision)

**High-Performance Generation**
- Bulk generation: 10,000+ message pairs in minutes
- Parallel processing with configurable worker threads
- Memory-efficient streaming for large datasets
- Progress tracking and comprehensive reporting

**Advanced Validation**
- XSD compliance checking with detailed reports
- Operational compliance validation (address completeness, settlement methods)
- BIC format validation and country extraction
- Decimal formatting verification

**Multi-Country Support**
- 20+ European financial institutions pre-configured
- Realistic company names, addresses, and BIC codes
- Country-specific IBAN generation
- Cross-border payment scenarios

### Technical Architecture

```
swift_message_generator.py     # Core message generation engine
├── Message Types
│   ├── PACS.008 (Payment Instructions)
│   └── PACS.002 (Status Reports)
├── Compliance Modules
│   ├── TARGET2 RTGS validation
│   ├── CBPR+ routing compliance
│   └── ISO 20022 XSD validation
└── Data Models
    ├── Party identification
    ├── Financial institutions
    └── Payment details

large_batch_generate.py        # High-volume generation tool
├── Parallel Processing
├── Progress Monitoring
└── Performance Analytics
```

## HOW - Getting Started

### Quick Start Examples

#### 1. Generate a Single PACS.008 Payment

```bash
python swift_message_generator.py generate-pacs008 \
  --amount 25000.00 \
  --currency EUR \
  --debtor-name "ACME Corporation Ltd" \
  --debtor-bic DEUTDEFF \
  --creditor-name "Global Trading SA" \
  --creditor-bic BNPAFRPP \
  --debtor-iban DE89370400440532013000 \
  --creditor-iban FR1420041010050500013M02606 \
  --remittance-info "Payment for commercial contract CT-2024-789" \
  --output my_payment.xml
```

#### 2. Generate Corresponding PACS.002 Status Report

```bash
python swift_message_generator.py generate-pacs002 \
  --from-pacs008 messages/my_payment.xml \
  --transaction-status ACCP \
  --status-reason "Payment processed successfully" \
  --instructing-agent-bic BNPAFRPP \
  --instructed-agent-bic DEUTDEFF \
  --delay-minutes "5-30"
```

#### 3. Bulk Generation for Testing

```bash
# Generate 1,000 message pairs with 8 parallel workers
python large_batch_generate.py --count 1000 --workers 8
```

#### 4. Validate Message Compliance

```bash
python swift_message_generator.py validate-xsd messages/my_payment.xml
```

### Advanced Usage

#### Production-Ready Messages with Business Application Header

```bash
python swift_message_generator.py generate-production-pacs008 \
  --from-bic DEUTDEFF \
  --to-bic BNPAFRPP \
  --amount 50000.00 \
  --currency EUR \
  --debtor-name "Deutsche Bank AG" \
  --debtor-bic DEUTDEFF \
  --creditor-name "BNP Paribas SA" \
  --creditor-bic BNPAFRPP
```

#### Extract Message IDs for Testing

```bash
python swift_message_generator.py extract-ids messages/my_payment.xml
```

### Configuration Options

#### Payment Types
- **TARGET2 Optimized**: `HIGH` priority, `URGP` service level, `INST` local instrument
- **SEPA Compliant**: `SEPA` service level with category purpose codes
- **Custom**: Configurable priority, service levels, and purpose codes

#### Settlement Methods
- **RTGS**: Real-time gross settlement (TARGET2)
- **CLRG**: Clearing system settlement
- **INDA**: Bilateral settlement

#### Charge Bearer Options
- **SLEV**: Service level default (recommended for TARGET2)
- **SHAR**: Shared charges
- **OUR**: Sender pays all charges
- **BEN**: Receiver pays all charges

## Performance & Scale

### Benchmarks
- **Single Message**: < 100ms generation time
- **Bulk Generation**: 32+ messages/second sustained throughput
- **Memory Usage**: < 50MB for 10,000 message generation
- **File Output**: 20,000 XML files (819M transaction volume) in 10 minutes

### Scalability Features
- Configurable parallel workers (1-32 threads)
- Progress monitoring with real-time statistics
- Memory-efficient streaming for large datasets
- Comprehensive generation reports with JSON summaries

## Message Structure Examples

### PACS.008 Structure
```xml
<Document xmlns="urn:iso:std:iso:20022:tech:xsd:pacs.008.001.08">
  <FIToFICstmrCdtTrf>
    <GrpHdr>
      <MsgId>20250901-DEUTDEFF-001</MsgId>
      <CreDtTm>2025-09-01T10:30:15.123</CreDtTm>
      <SttlmInf>
        <SttlmMtd>RTGS</SttlmMtd>
        <ClrSys><Cd>TARGET2</Cd></ClrSys>
      </SttlmInf>
    </GrpHdr>
    <CdtTrfTxInf>
      <PmtTpInf>
        <InstrPrty>HIGH</InstrPrty>
        <SvcLvl><Cd>URGP</Cd></SvcLvl>
      </PmtTpInf>
      <!-- Payment details, parties, accounts -->
    </CdtTrfTxInf>
  </FIToFICstmrCdtTrf>
</Document>
```


## Showcase processing SWIFT MX messages with Snowflake

### Snowflake system setup
Log in to your Snowflake account and create the following objects:

```sql
--- create add OPERATIONS database

USE ROLE ACCOUNTADMIN;
--DROP DATABASE IF EXISTS OPERATIONS;
CREATE DATABASE IF NOT EXISTS OPERATIONS;
USE DATABASE OPERATIONS;

-- Schema for RAW layer - Version 001
--DROP SCHEMA IF EXISTS CLR_RAW_v001;
CREATE SCHEMA IF NOT EXISTS CLR_RAW_v001 COMMENT = 'Clearing And Settlement';

-- Schema for Aggregation layer - Version 001
--DROP SCHEMA IF EXISTS CLR_AGG_v001;
CREATE SCHEMA IF NOT EXISTS CLR_AGG_v001 COMMENT = 'Aggregastion layer - Clearing And Settlement';

-- Schema for Data Product layer - Version 001
--DROP SCHEMA IF EXISTS CLR_DAP_v001;
CREATE SCHEMA IF NOT EXISTS CLR_DAP_v001 COMMENT = 'Data Products - Clearing And Settlement';

CREATE ROLE IF NOT EXISTS CICD;

GRANT USAGE ON DATABASE OPERATIONS TO ROLE CICD;
GRANT USAGE ON SCHEMA CLR_RAW_v001 TO ROLE CICD;
GRANT USAGE ON SCHEMA CLR_AGG_v001 TO ROLE CICD;
GRANT USAGE ON SCHEMA CLR_DAP_v001 TO ROLE CICD;

GRANT CREATE TABLE, CREATE VIEW, CREATE DYNAMIC TABLE, CREATE STAGE, CREATE FILE FORMAT, CREATE FUNCTION ON SCHEMA CLR_RAW_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA CLR_RAW_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON FUTURE TABLES IN SCHEMA CLR_RAW_v001 TO ROLE CICD;

GRANT CREATE TABLE, CREATE VIEW, CREATE DYNAMIC TABLE, CREATE STAGE, CREATE FILE FORMAT, CREATE FUNCTION ON SCHEMA CLR_AGG_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA CLR_AGG_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON FUTURE TABLES IN SCHEMA CLR_AGG_v001 TO ROLE CICD;

GRANT CREATE TABLE, CREATE VIEW, CREATE DYNAMIC TABLE, CREATE STAGE, CREATE FILE FORMAT, CREATE FUNCTION ON SCHEMA CLR_DAP_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA CLR_DAP_v001 TO ROLE CICD;
GRANT SELECT, INSERT, UPDATE, DELETE ON FUTURE TABLES IN SCHEMA CLR_DAP_v001 TO ROLE CICD;
```

Create a landing zone (also known as a stage) to store the RAW SWIFT messages in MX (XML) format, as well as a file parser and a key/value (VARIANT) table.

```sql
USE SCHEMA CLR_RAW_v001;
USE ROLE CICD;

-- file parser
CREATE OR REPLACE FILE FORMAT XML_FILE_FORMAT
  TYPE = XML
  STRIP_OUTER_ELEMENT = TRUE;  -- optional, keeps the XML cleaner

CREATE OR REPLACE STAGE ICG_RAW_SWIFT_INBOUND
  FILE_FORMAT = ( 
    TYPE = 'XML' 
  )
  COMMENT = 'Inbound staging area for raw SWIFT ISO20022 XML messages (pacs.008, pacs.002, etc.)';

CREATE OR REPLACE TABLE ICG_RAW_SWIFT_MESSAGES (
    FILE_NAME   STRING,
    LOAD_TS     TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP,
    RAW_XML     VARIANT
);
```

To improve the clarity of the data structure, we use separate schemas for correlated and aggregated data extracted from the RAW layer. Dynamic Tables provide a simple, declarative way to extract the required information from the SWIFT MX messages in the RAW layer. Dynamic Tables are very resource efficient and only process records that have been changed (inserted, updated or deleted) in the base table.

We create a Dynamic Table for each SWIFT message type.

```sql
USE SCHEMA CLR_AGG_v001;
USE ROLE CICD;

CREATE OR REPLACE DYNAMIC TABLE ICG_AGG_SWIFT_PACS008
TARGET_LAG = '60 minutes' -- data freshness
WAREHOUSE = MD_TEST_WH
AS
SELECT 
    -- Source metadata
    FILE_NAME as source_filename,
    LOAD_TS as source_load_timestamp,
    
    -- Group Header Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[0]."$"')::STRING AS message_id,
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[1]."$"')::STRING AS TIMESTAMP_NTZ) AS creation_datetime,

    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[2]."$"')::INTEGER AS number_of_transactions,
    
    -- Group Header Settlement Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[3]."@Ccy"')::STRING AS group_settlement_currency,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[3]."$"')::DECIMAL(18,2) AS group_settlement_amount,
    
    -- Settlement Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[4]."$"[0]."$"')::STRING AS settlement_method,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[4]."$"[1]."$"."$"')::STRING AS clearing_system_code,
    
    -- Payment Identification
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"[0]."$"')::STRING AS instruction_id,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"[1]."$"')::STRING AS end_to_end_id,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"[2]."$"')::STRING AS transaction_id,
    
    -- Payment Type Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[1]."$"[0]."$"')::STRING AS instruction_priority,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[1]."$"[1]."$"."$"')::STRING AS service_level_code,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[1]."$"[2]."$"."$"')::STRING AS local_instrument_code,
    
    -- Transaction Amount
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[2]."@Ccy"')::STRING AS transaction_currency,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[2]."$"')::DECIMAL(18,2) AS transaction_amount,
    
    -- Settlement Date and Charges
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::DATE AS interbank_settlement_date,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[4]."$"')::STRING AS charges_bearer,
    
    -- Agent Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[5]."$"."$"."$"')::STRING AS instructing_agent_bic,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[6]."$"."$"."$"')::STRING AS instructed_agent_bic,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[7]."$"."$"."$"')::STRING AS debtor_agent_bic,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[8]."$"."$"."$"')::STRING AS creditor_agent_bic,
    
    -- Debtor Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[0]."$"')::STRING AS debtor_name,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[0]."$"')::STRING AS debtor_street,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[1]."$"')::STRING AS debtor_postal_code,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[2]."$"')::STRING AS debtor_city,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[3]."$"')::STRING AS debtor_country,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[10]."$"."$"."$"')::STRING AS debtor_iban,
    
    -- Creditor Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[0]."$"')::STRING AS creditor_name,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[0]."$"')::STRING AS creditor_street,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[1]."$"')::STRING AS creditor_postal_code,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[2]."$"')::STRING AS creditor_city,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[3]."$"')::STRING AS creditor_country,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[12]."$"."$"."$"')::STRING AS creditor_iban,
    
    -- Remittance Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[13]."$"."$"')::STRING AS remittance_information,
    
    -- Analytics Fields
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[2]."$"')::DECIMAL(18,2) >= 100000 THEN TRUE
        ELSE FALSE
    END AS is_high_value_payment,
    
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[4]."$"[1]."$"."$"')::STRING = 'TARGET2' THEN TRUE
        ELSE FALSE
    END AS is_target2_payment,
    
    CONCAT(
        COALESCE(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[3]."$"')::STRING, 'UNKNOWN'),
        ' -> ',
        COALESCE(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[3]."$"')::STRING, 'UNKNOWN')
    ) AS payment_corridor,
    
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[9]."$"[1]."$"[3]."$"')::STRING = 
             GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[11]."$"[1]."$"[3]."$"')::STRING THEN 'DOMESTIC'
        ELSE 'CROSS_BORDER'
    END AS payment_type_classification,
    
    -- Processing metadata
    CURRENT_TIMESTAMP() AS parsed_at,
    LENGTH(RAW_XML::STRING) AS xml_size_bytes

FROM CLR_RAW_v001.ICG_RAW_SWIFT_MESSAGES
WHERE RAW_XML IS NOT NULL
  AND (FILE_NAME ILIKE '%pacs008%' OR RAW_XML::STRING ILIKE '%FIToFICstmrCdtTrf%');


CREATE OR REPLACE DYNAMIC TABLE ICG_AGG_SWIFT_PACS002
TARGET_LAG = '60 minutes'
WAREHOUSE = MD_TEST_WH
AS
SELECT 
    -- Source metadata
    FILE_NAME as source_filename,
    LOAD_TS as source_load_timestamp,
    
    -- Group Header Information (array index 0)
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[0]."$"')::STRING AS message_id,
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[1]."$"')::STRING AS TIMESTAMP_NTZ) AS creation_datetime, -- <CreDtTm>

    
    -- Agent Information from Group Header
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[2]."$"."$"."$"')::STRING AS instructing_agent_bic,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[0]."$"[3]."$"."$"."$"')::STRING AS instructed_agent_bic,
    
    -- Original Group Information and Status (array index 1)
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"')::STRING AS original_message_id,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[1]."$"')::STRING AS original_message_name_id,
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[2]."$"')::STRING AS TIMESTAMP_NTZ) AS original_creation_datetime, -- <OrgnlCreDtTm>
    
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::STRING AS group_status,
    
    -- Transaction Information and Status (array index 2)
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[0]."$"')::STRING AS original_end_to_end_id,
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING AS transaction_status,
    
    -- Status Reason Information
    GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[2]."$"."$"')::STRING AS status_reason,
    
    -- Additional fields that might be present (with safe extraction)
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[3]."$"')::STRING AS STRING) AS original_instruction_id,
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[4]."$"')::STRING AS STRING) AS original_transaction_id,
    TRY_CAST(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[5]."$"')::STRING AS TIMESTAMP_NTZ) AS acceptance_datetime,
    
    -- Derived Analytics Fields
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'ACCP' THEN 'ACCEPTED'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'RJCT' THEN 'REJECTED'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'PDNG' THEN 'PENDING'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'ACSC' THEN 'ACCEPTED_SETTLEMENT_COMPLETED'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'ACSP' THEN 'ACCEPTED_SETTLEMENT_IN_PROCESS'
        ELSE GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING
    END AS transaction_status_description,
    
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::STRING = 'ACCP' THEN 'ACCEPTED'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::STRING = 'RJCT' THEN 'REJECTED'
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::STRING = 'PDNG' THEN 'PENDING'
        ELSE GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[3]."$"')::STRING
    END AS group_status_description,
    
    -- Check if this is a positive or negative response
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING IN ('ACCP', 'ACSC', 'ACSP') THEN TRUE
        ELSE FALSE
    END AS is_positive_response,
    
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[2]."$"[1]."$"')::STRING = 'RJCT' THEN TRUE
        ELSE FALSE
    END AS is_rejection,
    
    -- Check if this is related to PACS.008
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[1]."$"')::STRING = 'pacs.008.001.08' THEN TRUE
        ELSE FALSE
    END AS is_pacs008_response,
    
    -- Extract date from original message ID for correlation
    CASE 
        WHEN GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"')::STRING LIKE '20%-%-%' THEN
            SUBSTR(GET_PATH(PARSE_XML(RAW_XML::STRING), '$[1]."$"[0]."$"')::STRING, 1, 8)
        ELSE NULL
    END AS original_message_date,
    
    -- Processing metadata
    CURRENT_TIMESTAMP() AS parsed_at,
    LENGTH(RAW_XML::STRING) AS xml_size_bytes

FROM CLR_RAW_v001.ICG_RAW_SWIFT_MESSAGES
WHERE RAW_XML IS NOT NULL
  AND (FILE_NAME ILIKE '%pacs002%' OR RAW_XML::STRING ILIKE '%FIToFIPmtStsRpt%');
```

For better structuring, we use a dedicated schema for all data products (gold layer), where we employ a dynamic table on top of the SWIFT message-specific dynamic tables to join the payment and status results in one row.


```sql
USE SCHEMA CLR_DAP_v001;
USE ROLE CICD;

CREATE OR REPLACE DYNAMIC TABLE ICG_DAP_SWIFT_JOIN_PACS008_002
TARGET_LAG = '60 minutes'
WAREHOUSE = MD_TEST_WH
AS
SELECT
    -- Join keys
    p008.message_id                AS pacs008_message_id,
    p002.original_message_id       AS pacs002_original_message_id,
    
    -- Transaction-level correlation
    p008.end_to_end_id             AS pacs008_end_to_end_id,
    p002.original_end_to_end_id    AS pacs002_original_end_to_end_id,
    
    -- Status from pacs.002
    p002.transaction_status,
    p002.transaction_status_description,
    p002.group_status,
    p002.group_status_description,
    p002.status_reason,
    p002.is_rejection,
    p002.is_positive_response,
    
    -- Payment details from pacs.008
    p008.transaction_currency,
    p008.transaction_amount,
    p008.debtor_name,
    p008.creditor_name,
    p008.payment_corridor,
    p008.payment_type_classification,
    p008.is_high_value_payment,
    p008.is_target2_payment,
    
    -- Metadata
    p008.source_filename   AS pacs008_file,
    p002.source_filename   AS pacs002_file,
    p008.source_load_timestamp AS pacs008_load_timestamp,
    p002.source_load_timestamp AS pacs002_load_timestamp,
    DATEDIFF('minutes', p002.ORIGINAL_CREATION_DATETIME, p002.CREATION_DATETIME) AS ack_time,
    CURRENT_TIMESTAMP() AS joined_at
    
FROM CLR_AGG_v001.ICG_AGG_SWIFT_PACS008 p008
LEFT JOIN CLR_AGG_v001.ICG_AGG_SWIFT_PACS002 p002
    ON p002.original_message_id = p008.message_id
   AND (
        p002.original_end_to_end_id = p008.end_to_end_id
        OR p002.original_transaction_id = p008.transaction_id
   );
```


### Generate 10,000 pairs of SWIFT messages
```bash
python large_batch_generate.py --count 10000
```

### Setup connection from your local host to your Snowflake account
Create a snow cli config `~/.snowflake/config.toml`

```toml
[connections.sfseeurope-svc_cicd_user]
account = "sfseeurope-demo_mdaeppen"
user = "SVC_CICD"
database = "DATAOPS"
schema = "IOT_RAW_v001"
warehouse = "MD_TEST_WH"
authenticator = "snowflake"
password = " <your secure PAT token> "
```

### Upload the generated messages to the Snowflake stage "ICG_RAW_SWIFT_INBOUND"

```bash
cd messages && snow stage copy "*.xml" @OPERATIONS.CLR_RAW_V001.ICG_RAW_SWIFT_INBOUND --connection sfseeurope-svc_cicd --overwrite --parallel 8 --auto-compress
```


### COPY messages into Table
Copy MX SWIFT messages form stage ICG_RAW_SWIFT_INBOUND into ICG_RAW_SWIFT_MESSAGES

```bash
ALTER WAREHOUSE MD_TEST_WH SET WAREHOUSE_SIZE = 'XLARGE';

COPY INTO ICG_RAW_SWIFT_MESSAGES (FILE_NAME, RAW_XML)
FROM (
  SELECT 
      METADATA$FILENAME,
      $1
  FROM @ICG_RAW_SWIFT_INBOUND
)
FILE_FORMAT = (FORMAT_NAME = XML_FILE_FORMAT)
ON_ERROR = 'CONTINUE';

ALTER WAREHOUSE MD_TEST_WH SET WAREHOUSE_SIZE = 'XSMALL';
```

### Use Cases & Applications
With the insights from the joined view, organizations can optimize payment processing by identifying the most efficient execution routes, understanding dominant transaction patterns, and strengthening transparency across payment flows. This enables better risk management, supports anti-money laundering controls, and ensures effective sanction screening.