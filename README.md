# E-Commerce Data Engineering Platform

An end-to-end batch ETL and data warehousing project
built using Python, SQL, Pandas, NumPy and PostgreSQL.

## Technologies

- Python
- SQL
- Pandas
- NumPy
- Faker
- PostgreSQL
- Psycopg2
- Git and Linux

## Architecture

```mermaid
flowchart TD
    A[Synthetic Data Generation] --> B[Raw CSV Data]
    B --> C[Data Extraction]
    C --> D[Invalid Data Injection]
    D --> E[Data Validation]
    E --> F[Data Transformation]
    F --> G[Rejected Records]
    F --> H[Clean Records]
    H --> I[PostgreSQL Source Database]
    I --> J[Star Schema Data Warehouse]
    J --> K[Incremental Loading]
    K --> L[Data Quality Checks]
```

## Dataset

The project uses synthetic data generated with Faker
and NumPy.

| Dataset | Records generated |
|---|---:|
| Customers | 50,000 |
| Products | 10,000 |
| Orders | 500,000 |

## Key Features

- Synthetic data generation
- CSV data extraction
- Missing-value and duplicate checks
- Data validation and cleaning
- Invalid-record separation
- PostgreSQL data loading
- Dimensional data modelling
- Star schema data warehousing
- Incremental fact loading
- Referential integrity checks

## Data Warehouse

The source database contains customers, products and
orders tables.

The warehouse contains:

- dim_customer
- dim_product
- dim_date
- fact_orders
- pipeline_control

The incremental fact loader identifies new orders
using a NOT EXISTS condition.

## Verified Results

| Metric | Result |
|---|---:|
| Source orders | 499,993 |
| Warehouse orders | 499,993 |
| Missing warehouse orders | 0 |
| Invalid customer references | 0 |
| Invalid product references | 0 |
| Invalid date references | 0 |
| New rows on unchanged-data rerun | 0 |

These results were recorded on the original local
database. Results may vary when generating new
synthetic data.

## Local Setup

Create and activate a virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
mkdir -p data/raw data/processed
```

Configure PostgreSQL credentials and create a fresh
database for the project.

```bash
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=ecommerce_db_demo
export DB_USER=postgres
read -rsp "PostgreSQL password: " DB_PASSWORD
export DB_PASSWORD
export PGPASSWORD="$DB_PASSWORD"
echo
createdb -h "$DB_HOST" -U "$DB_USER" "$DB_NAME"
```

## Pipeline Execution

Run the following commands from the project root.
Use a fresh database for the initial setup.

```bash
psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" \
-v ON_ERROR_STOP=1 -f sql/schema.sql

python src/data_generator/generate_data.py
python src/extract/extract_data.py
python src/validate/inject_bad_data.py
python src/validate/validate_data.py
python src/transform/transform_data.py
python src/load/load_data.py

psql -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" \
-v ON_ERROR_STOP=1 -f sql/load_dimensions.sql

python src/load/incremental_load.py
python src/validate/warehouse_quality_check.py
```

The existing database has passed warehouse quality
and repeat-load checks. Fresh installation
instructions have not yet been independently tested.

## Data Security

Database credentials are supplied through environment
variables. Generated datasets, passwords, virtual
environments and runtime logs are excluded from Git.

## Author

Sufiyan Shaikh
