# Manufacturing Quality Analysis Project

A complete SQL-based analysis project for manufacturing quality data with easy-to-use query interfaces.

## 📁 Project Structure

```
Manufacturing-Quality-Analysis/
├── quality_analysis.db          # SQLite database (created after setup)
├── manufacturing_quality_data.csv  # Sample dataset
├── setup_database.ps1          # Database setup script
├── run_query.py                # Python query interface
├── query_interface.html        # Web interface (for reference)
└── README.md                   # This file
```

## 🚀 Quick Start

### Step 1: Setup Database

Run the setup script to create the database:

```powershell
.\setup_database.ps1
```

This will:
- Create sample manufacturing quality data
- Set up SQLite database
- Import all data
- Show summary statistics

### Step 2: Run Queries

You have **3 ways** to run queries:

#### **Method 1: Python Script (Easiest - Recommended)**

```powershell
python run_query.py
```

Then type your SQL queries interactively:
```
SQL> SELECT * FROM manufacturing_quality LIMIT 5;
SQL> SELECT product_name, AVG(quality_score) FROM manufacturing_quality GROUP BY product_name;
SQL> exit
```

#### **Method 2: SQLite Command Line**

```powershell
sqlite3 quality_analysis.db
```

Then inside SQLite:
```sql
SELECT * FROM manufacturing_quality LIMIT 10;
.quit
```

#### **Method 3: Direct Query**

```powershell
sqlite3 quality_analysis.db "SELECT COUNT(*) FROM manufacturing_quality;"
```

## 📊 Database Schema

**Table: `manufacturing_quality`**

| Column | Type | Description |
|--------|------|-------------|
| batch_id | TEXT | Unique batch identifier |
| production_date | DATE | Date of production |
| production_time | TIME | Time of production |
| product_name | TEXT | Product name (Widget A, Widget B, etc.) |
| production_line | TEXT | Production line (Line 1-5) |
| machine_id | TEXT | Machine identifier |
| operator_id | TEXT | Operator identifier |
| shift | TEXT | Shift (Morning/Afternoon/Night) |
| quantity_produced | INTEGER | Total quantity produced |
| quantity_passed | INTEGER | Quantity that passed quality check |
| defect_count | INTEGER | Number of defects found |
| defect_type | TEXT | Type of defect (if any) |
| quality_score | REAL | Quality score (0-100) |
| temperature | REAL | Production temperature |
| pressure | REAL | Production pressure |
| speed | REAL | Production speed |
| pass_rate | REAL | Pass rate percentage |
| status | TEXT | PASS or FAIL |

## 💡 Sample Queries

### 1. View All Records
```sql
SELECT * FROM manufacturing_quality LIMIT 10;
```

### 2. Quality Analysis by Product
```sql
SELECT 
    product_name,
    COUNT(*) as total_batches,
    ROUND(AVG(quality_score), 2) as avg_quality_score,
    ROUND(AVG(pass_rate), 2) as avg_pass_rate,
    SUM(defect_count) as total_defects
FROM manufacturing_quality
GROUP BY product_name
ORDER BY avg_quality_score DESC;
```

### 3. Defects by Production Line
```sql
SELECT 
    production_line,
    COUNT(*) as batches,
    SUM(defect_count) as total_defects,
    ROUND(AVG(pass_rate), 2) as avg_pass_rate
FROM manufacturing_quality
GROUP BY production_line
ORDER BY total_defects DESC;
```

### 4. Failed Batches Analysis
```sql
SELECT 
    batch_id,
    product_name,
    production_line,
    defect_count,
    defect_type,
    quality_score,
    pass_rate
FROM manufacturing_quality
WHERE status = 'FAIL'
ORDER BY defect_count DESC;
```

### 5. Quality by Shift
```sql
SELECT 
    shift,
    COUNT(*) as batches,
    ROUND(AVG(quality_score), 2) as avg_quality,
    ROUND(AVG(pass_rate), 2) as avg_pass_rate,
    SUM(defect_count) as total_defects
FROM manufacturing_quality
GROUP BY shift;
```

### 6. Most Common Defect Types
```sql
SELECT 
    defect_type,
    COUNT(*) as occurrence_count,
    SUM(defect_count) as total_defects,
    ROUND(AVG(quality_score), 2) as avg_quality_when_defect
FROM manufacturing_quality
WHERE defect_type IS NOT NULL
GROUP BY defect_type
ORDER BY total_defects DESC;
```

### 7. Operator Performance
```sql
SELECT 
    operator_id,
    COUNT(*) as batches_handled,
    ROUND(AVG(quality_score), 2) as avg_quality,
    SUM(defect_count) as total_defects
FROM manufacturing_quality
GROUP BY operator_id
ORDER BY avg_quality DESC;
```

### 8. Machine Performance
```sql
SELECT 
    machine_id,
    COUNT(*) as batches,
    ROUND(AVG(quality_score), 2) as avg_quality,
    SUM(defect_count) as total_defects,
    ROUND(AVG(pass_rate), 2) as avg_pass_rate
FROM manufacturing_quality
GROUP BY machine_id
ORDER BY total_defects ASC;
```

## 🎯 Analysis Questions You Can Answer

1. **Which product has the best quality?**
2. **Which production line has the most defects?**
3. **Which shift produces the highest quality?**
4. **What are the most common defect types?**
5. **Which operators perform best?**
6. **Which machines need maintenance?**
7. **What's the overall pass rate?**
8. **Are there any trends over time?**

## 📝 Notes

- The database uses SQLite (file-based, no server needed)
- All queries are read-only (SELECT only)
- Sample data includes 10+ batches with realistic quality metrics
- You can expand the dataset by modifying `setup_database.ps1`

## 🔧 Troubleshooting

**Issue: Database not found**
- Run `.\setup_database.ps1` first

**Issue: Python not found**
- Use Method 2 (SQLite command line) instead
- Or install Python from python.org

**Issue: SQLite not found**
- Restart your terminal after SQLite installation
- Or use the full path to sqlite3.exe

## 📚 Next Steps

1. Try all the sample queries
2. Write your own analysis queries
3. Expand the dataset with more records
4. Create custom reports
5. Export results to CSV for further analysis

---

**Happy Analyzing! 🎉**
