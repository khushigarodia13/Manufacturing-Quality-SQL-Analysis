# 🚀 Quick Start Guide

## ✅ Your Project is Ready!

The **Manufacturing Quality Analysis** database has been set up successfully!

## 📊 What You Have

- ✅ SQLite database: `quality_analysis.db`
- ✅ Sample manufacturing data (10+ batches)
- ✅ Ready-to-use query interfaces

## 🎯 How to Run Queries (Choose One)

### **Option 1: Python Script (Easiest) ⭐**

```powershell
python run_query.py
```

Then type queries like:
```
SQL> SELECT * FROM manufacturing_quality LIMIT 5;
SQL> SELECT product_name, AVG(quality_score) FROM manufacturing_quality GROUP BY product_name;
```

**Commands:**
- Type your SQL query and press Enter
- Type `help` to see sample queries
- Type `exit` or `quit` to stop

### **Option 2: SQLite Command Line**

```powershell
sqlite3 quality_analysis.db
```

Then inside SQLite:
```sql
SELECT * FROM manufacturing_quality LIMIT 10;
.quit
```

### **Option 3: One-Line Query**

```powershell
sqlite3 quality_analysis.db "SELECT COUNT(*) FROM manufacturing_quality;"
```

## 💡 Try These Queries Right Now!

### 1. View All Data
```sql
SELECT * FROM manufacturing_quality;
```

### 2. Quality by Product
```sql
SELECT 
    product_name,
    COUNT(*) as batches,
    ROUND(AVG(quality_score), 2) as avg_quality
FROM manufacturing_quality
GROUP BY product_name;
```

### 3. Find Failed Batches
```sql
SELECT * FROM manufacturing_quality WHERE status = 'FAIL';
```

### 4. Defects by Production Line
```sql
SELECT 
    production_line,
    SUM(defect_count) as total_defects
FROM manufacturing_quality
GROUP BY production_line;
```

## 📁 Project Location

Your project is in:
```
C:\Users\HP\Manufacturing-Quality-Analysis\
```

## 🎉 You're All Set!

Just run `python run_query.py` and start analyzing!
