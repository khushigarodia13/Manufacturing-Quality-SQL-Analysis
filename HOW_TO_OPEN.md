# 📍 How to Open SQLite Database

## 🗂️ Database Location

Your database is located at:
```
C:\Users\HP\Manufacturing-Quality-Analysis\quality_analysis.db
```

## 🚀 3 Ways to Open It

### **Method 1: Using Batch File (Easiest!) ⭐**

1. Open File Explorer
2. Navigate to: `C:\Users\HP\Manufacturing-Quality-Analysis`
3. **Double-click** `run_queries.bat`
4. A command window will open - just type your SQL queries!

### **Method 2: Using PowerShell/Command Prompt**

1. **Open PowerShell or Command Prompt**
   - Press `Win + X` and select "Windows PowerShell" or "Terminal"
   - Or press `Win + R`, type `cmd`, press Enter

2. **Navigate to the project folder:**
   ```powershell
   cd C:\Users\HP\Manufacturing-Quality-Analysis
   ```

3. **Run SQLite:**
   ```powershell
   sqlite3 quality_analysis.db
   ```

4. **Type your queries:**
   ```sql
   SELECT * FROM manufacturing_quality LIMIT 5;
   .quit
   ```

### **Method 3: Direct Path (One-Line Queries)**

Open PowerShell/Command Prompt and run:
```powershell
sqlite3 "C:\Users\HP\Manufacturing-Quality-Analysis\quality_analysis.db" "SELECT COUNT(*) FROM manufacturing_quality;"
```

## 📝 Step-by-Step (Method 2 - Detailed)

1. **Open PowerShell:**
   - Press `Windows Key`
   - Type `PowerShell`
   - Press Enter

2. **Copy and paste this command:**
   ```powershell
   cd C:\Users\HP\Manufacturing-Quality-Analysis
   ```

3. **Press Enter**

4. **Run SQLite:**
   ```powershell
   sqlite3 quality_analysis.db
   ```

5. **You'll see the SQLite prompt:**
   ```
   SQLite version 3.51.2
   Enter ".help" for usage hints.
   sqlite> 
   ```

6. **Type your query:**
   ```sql
   SELECT * FROM manufacturing_quality LIMIT 5;
   ```

7. **Press Enter** to see results

8. **Type `.quit`** to exit

## 🎯 Quick Test

Try this to verify it works:
```powershell
cd C:\Users\HP\Manufacturing-Quality-Analysis
sqlite3 quality_analysis.db "SELECT COUNT(*) as total_batches FROM manufacturing_quality;"
```

You should see: `10` (total batches in database)

## 💡 Pro Tips

- **Use the batch file** (`run_queries.bat`) - it's the easiest!
- **Press Tab** for auto-completion in SQLite
- **Type `.help`** in SQLite to see all commands
- **Type `.tables`** to see all tables
- **Type `.schema`** to see table structure

## 🆘 Troubleshooting

**"sqlite3: command not found"**
- Restart your PowerShell/Command Prompt
- Or use the full path: `C:\Program Files\SQLite\sqlite3.exe`

**"Cannot find path"**
- Make sure you're in the right directory
- Check: `dir` should show `quality_analysis.db`

**Database not found**
- Run `setup_database.ps1` first to create the database
