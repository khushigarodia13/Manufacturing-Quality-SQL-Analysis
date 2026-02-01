# PowerShell script to set up SQLite database for Manufacturing Quality Analysis

Write-Host "Setting up Manufacturing Quality Analysis Database..." -ForegroundColor Green
Write-Host ""

# Refresh PATH
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Check if CSV exists, if not, create a sample one
if (-not (Test-Path "manufacturing_quality_data.csv")) {
    Write-Host "Creating sample dataset..." -ForegroundColor Yellow
    
    # Create sample CSV with manufacturing data
    $csvContent = @"
batch_id,production_date,production_time,product_name,production_line,machine_id,operator_id,shift,quantity_produced,quantity_passed,defect_count,defect_type,quality_score,temperature,pressure,speed,pass_rate,status
BATCH_1001,2023-01-15,08:30:00,Widget A,Line 1,Machine_1,Operator_1,Morning,500,495,5,Surface Defect,92.5,25.3,120.5,75.2,99.0,PASS
BATCH_1002,2023-01-15,09:15:00,Widget B,Line 2,Machine_2,Operator_2,Morning,750,750,0,,98.2,24.8,115.3,82.1,100.0,PASS
BATCH_1003,2023-01-15,10:00:00,Widget C,Line 3,Machine_3,Operator_3,Morning,300,285,15,Dimensional Error,85.0,26.1,125.8,68.5,95.0,PASS
BATCH_1004,2023-01-15,11:20:00,Component X,Line 1,Machine_4,Operator_4,Morning,600,570,30,Material Flaw,88.5,23.9,118.2,71.3,95.0,PASS
BATCH_1005,2023-01-15,14:30:00,Widget A,Line 2,Machine_5,Operator_5,Afternoon,450,445,5,Assembly Issue,93.1,25.7,122.4,78.9,98.9,PASS
BATCH_1006,2023-01-16,08:45:00,Component Y,Line 3,Machine_1,Operator_6,Morning,800,760,40,Surface Defect,87.2,24.5,119.6,73.4,95.0,PASS
BATCH_1007,2023-01-16,10:30:00,Widget B,Line 4,Machine_2,Operator_7,Morning,550,550,0,,99.5,25.1,121.8,80.2,100.0,PASS
BATCH_1008,2023-01-16,13:15:00,Widget C,Line 5,Machine_3,Operator_8,Afternoon,350,315,35,Dimensional Error,82.3,26.8,127.5,65.2,90.0,FAIL
BATCH_1009,2023-01-16,15:00:00,Component X,Line 1,Machine_4,Operator_9,Afternoon,700,700,0,,97.8,24.2,116.9,76.8,100.0,PASS
BATCH_1010,2023-01-17,08:00:00,Widget A,Line 2,Machine_5,Operator_10,Morning,500,475,25,Packaging Defect,90.5,25.4,123.1,74.6,95.0,PASS
"@
    
    $csvContent | Out-File -FilePath "manufacturing_quality_data.csv" -Encoding UTF8
    Write-Host "✅ Sample dataset created!" -ForegroundColor Green
}

Write-Host "Creating database and importing data..." -ForegroundColor Yellow

# Create SQL commands
$importCommands = @"
.mode csv
.import `"manufacturing_quality_data.csv`" quality_data_temp
"@

$importCommands | Out-File -FilePath "temp_import.txt" -Encoding ASCII -NoNewline

$transformSQL = @"
-- Create the final table
DROP TABLE IF EXISTS manufacturing_quality;
CREATE TABLE manufacturing_quality (
    batch_id TEXT PRIMARY KEY,
    production_date DATE,
    production_time TIME,
    product_name TEXT,
    production_line TEXT,
    machine_id TEXT,
    operator_id TEXT,
    shift TEXT,
    quantity_produced INTEGER,
    quantity_passed INTEGER,
    defect_count INTEGER,
    defect_type TEXT,
    quality_score REAL,
    temperature REAL,
    pressure REAL,
    speed REAL,
    pass_rate REAL,
    status TEXT
);

-- Import and transform data
INSERT INTO manufacturing_quality
SELECT 
    batch_id,
    production_date,
    production_time,
    product_name,
    production_line,
    machine_id,
    operator_id,
    shift,
    CAST(quantity_produced AS INTEGER) as quantity_produced,
    CAST(quantity_passed AS INTEGER) as quantity_passed,
    CAST(defect_count AS INTEGER) as defect_count,
    CASE WHEN defect_type = '' THEN NULL ELSE defect_type END as defect_type,
    CAST(quality_score AS REAL) as quality_score,
    CAST(temperature AS REAL) as temperature,
    CAST(pressure AS REAL) as pressure,
    CAST(speed AS REAL) as speed,
    CAST(pass_rate AS REAL) as pass_rate,
    status
FROM quality_data_temp
WHERE batch_id != 'batch_id';

-- Drop temporary table
DROP TABLE quality_data_temp;

-- Show summary
SELECT 
    COUNT(*) as total_batches,
    SUM(quantity_produced) as total_produced,
    SUM(defect_count) as total_defects,
    ROUND(AVG(quality_score), 2) as avg_quality_score,
    ROUND(AVG(pass_rate), 2) as avg_pass_rate
FROM manufacturing_quality;
"@

$transformSQL | Out-File -FilePath "temp_transform.sql" -Encoding UTF8

# Run import
Get-Content "temp_import.txt" | sqlite3 quality_analysis.db

# Run transformation
sqlite3 quality_analysis.db ".read temp_transform.sql"

# Clean up
Remove-Item "temp_import.txt" -ErrorAction SilentlyContinue
Remove-Item "temp_transform.sql" -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "✅ Database setup complete! File: quality_analysis.db" -ForegroundColor Green
Write-Host ""
Write-Host "To run queries:" -ForegroundColor Cyan
Write-Host "  sqlite3 quality_analysis.db" -ForegroundColor White
Write-Host ""
