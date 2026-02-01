"""
Generate sample manufacturing quality data
Creates a realistic dataset with production batches, quality metrics, defects, etc.
"""

import csv
import random
from datetime import datetime, timedelta

# Set random seed for reproducibility
random.seed(42)

# Sample data
products = ['Widget A', 'Widget B', 'Widget C', 'Component X', 'Component Y']
production_lines = ['Line 1', 'Line 2', 'Line 3', 'Line 4', 'Line 5']
operators = [f'Operator_{i}' for i in range(1, 21)]
defect_types = ['Dimensional Error', 'Surface Defect', 'Material Flaw', 'Assembly Issue', 'Packaging Defect', None]
shifts = ['Morning', 'Afternoon', 'Night']
machines = [f'Machine_{i}' for i in range(1, 16)]

# Generate data
records = []
start_date = datetime(2023, 1, 1)

for i in range(1, 2001):  # 2000 records
    record_date = start_date + timedelta(days=random.randint(0, 365))
    
    # Quality metrics
    temperature = round(random.uniform(20, 30), 2)
    pressure = round(random.uniform(100, 150), 2)
    speed = round(random.uniform(50, 100), 2)
    
    # Quality score (0-100)
    quality_score = round(random.uniform(70, 100), 2)
    
    # Defect status
    has_defect = random.random() < 0.15  # 15% defect rate
    defect_type = random.choice(defect_types) if has_defect else None
    defect_count = random.randint(1, 5) if has_defect else 0
    
    # Batch info
    batch_id = f"BATCH_{random.randint(1000, 9999)}"
    quantity_produced = random.randint(100, 1000)
    quantity_passed = quantity_produced - defect_count if has_defect else quantity_produced
    
    # Pass rate
    pass_rate = round((quantity_passed / quantity_produced) * 100, 2) if quantity_produced > 0 else 100
    
    record = {
        'batch_id': batch_id,
        'production_date': record_date.strftime('%Y-%m-%d'),
        'production_time': f"{random.randint(6, 22):02d}:{random.randint(0, 59):02d}:00",
        'product_name': random.choice(products),
        'production_line': random.choice(production_lines),
        'machine_id': random.choice(machines),
        'operator_id': random.choice(operators),
        'shift': random.choice(shifts),
        'quantity_produced': quantity_produced,
        'quantity_passed': quantity_passed,
        'defect_count': defect_count,
        'defect_type': defect_type if defect_type else '',
        'quality_score': quality_score,
        'temperature': temperature,
        'pressure': pressure,
        'speed': speed,
        'pass_rate': pass_rate,
        'status': 'PASS' if pass_rate >= 95 else 'FAIL'
    }
    
    records.append(record)

# Write to CSV
with open('manufacturing_quality_data.csv', 'w', newline='', encoding='utf-8') as f:
    if records:
        writer = csv.DictWriter(f, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

print(f"✅ Generated {len(records)} manufacturing quality records")
print("📁 File created: manufacturing_quality_data.csv")
