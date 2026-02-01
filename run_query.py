"""
Simple Python script to run SQL queries on the Manufacturing Quality database
Just run this script and type your queries!
"""

import sqlite3
import os
import sys

DB_FILE = 'quality_analysis.db'

def print_header():
    print("\n" + "="*70)
    print("🏭 MANUFACTURING QUALITY ANALYSIS - SQL Query Interface")
    print("="*70)
    print(f"\n📊 Database: {DB_FILE}")
    
    if not os.path.exists(DB_FILE):
        print("❌ Database file not found!")
        print("💡 Please run: .\\setup_database.ps1 first")
        sys.exit(1)
    
    print("✅ Database connected!")
    print("\n💡 Type your SQL queries below (type 'exit' or 'quit' to stop)")
    print("💡 Example: SELECT * FROM manufacturing_quality LIMIT 5;")
    print("="*70 + "\n")

def execute_query(conn, query):
    """Execute a query and display results"""
    try:
        cursor = conn.cursor()
        cursor.execute(query)
        
        # Get column names
        columns = [description[0] for description in cursor.description]
        
        # Fetch all results
        rows = cursor.fetchall()
        
        if not rows:
            print("✅ Query executed successfully. No results returned.\n")
            return
        
        # Print header
        print("\n" + "─"*70)
        print("RESULTS:")
        print("─"*70)
        
        # Calculate column widths
        col_widths = [len(str(col)) for col in columns]
        for row in rows:
            for i, val in enumerate(row):
                col_widths[i] = max(col_widths[i], len(str(val)) if val is not None else 4)
        
        # Print column headers
        header = " | ".join(str(col).ljust(col_widths[i]) for i, col in enumerate(columns))
        print(header)
        print("─" * len(header))
        
        # Print rows
        for row in rows:
            row_str = " | ".join(
                (str(val) if val is not None else "NULL").ljust(col_widths[i]) 
                for i, val in enumerate(row)
            )
            print(row_str)
        
        print("─"*70)
        print(f"✅ Total rows: {len(rows)}\n")
        
    except sqlite3.Error as e:
        print(f"❌ SQL Error: {e}\n")
    except Exception as e:
        print(f"❌ Error: {e}\n")

def show_sample_queries():
    """Show some sample queries"""
    samples = [
        ("View all records", "SELECT * FROM manufacturing_quality LIMIT 10;"),
        ("Quality by product", "SELECT product_name, COUNT(*) as batches, ROUND(AVG(quality_score), 2) as avg_quality FROM manufacturing_quality GROUP BY product_name;"),
        ("Defects by line", "SELECT production_line, SUM(defect_count) as total_defects, COUNT(*) as batches FROM manufacturing_quality GROUP BY production_line ORDER BY total_defects DESC;"),
        ("Failed batches", "SELECT batch_id, product_name, defect_count, quality_score, pass_rate FROM manufacturing_quality WHERE status = 'FAIL' ORDER BY defect_count DESC;"),
        ("Quality by shift", "SELECT shift, COUNT(*) as batches, ROUND(AVG(quality_score), 2) as avg_quality, ROUND(AVG(pass_rate), 2) as avg_pass_rate FROM manufacturing_quality GROUP BY shift;"),
    ]
    
    print("\n💡 Sample Queries:")
    print("─"*70)
    for i, (name, query) in enumerate(samples, 1):
        print(f"{i}. {name}")
        print(f"   {query}")
    print("─"*70 + "\n")

def main():
    print_header()
    
    # Connect to database
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    
    # Show sample queries
    show_sample_queries()
    
    # Interactive query loop
    query_buffer = []
    
    while True:
        try:
            # Get input
            if query_buffer:
                line = input("... ")
            else:
                line = input("SQL> ")
            
            # Check for exit
            if line.lower() in ['exit', 'quit', 'q']:
                break
            
            # Check for special commands
            if line.lower() == 'help':
                show_sample_queries()
                continue
            
            if line.lower() == 'clear':
                query_buffer = []
                print("Query cleared.\n")
                continue
            
            # Add to buffer
            query_buffer.append(line)
            
            # Check if query is complete (ends with semicolon)
            full_query = " ".join(query_buffer)
            if full_query.strip().endswith(';'):
                # Execute query
                execute_query(conn, full_query)
                query_buffer = []
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except EOFError:
            break
    
    conn.close()
    print("\n✅ Database connection closed. Goodbye!\n")

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!\n")
