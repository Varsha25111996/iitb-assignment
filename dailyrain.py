import psycopg2
import sys
import matplotlib.pyplot as plt

def fetch_rainfall_data(village_name):
    try:
       
        conn = psycopg2.connect(
            dbname="iitb",              
            user="postgres",           
            password="admin@123",  
            host="localhost",
            port="5432"
        )
        cur = conn.cursor()
        
       
        cur.execute("SELECT * FROM villagerain(%s);", (village_name,))
        data = cur.fetchall()

        conn.close()
        return data

    except Exception as e:
        print("Error:", e)
        return []

def plot_rainfall(data, village_name):
    if not data:
        print("No data found.")
        return

    dates = [row[1] for row in data]
    rainfall = [float(row[2]) for row in data]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(dates, rainfall, color='skyblue')
    plt.xlabel('Date')
    plt.ylabel('Rainfall (mm)')
    plt.title(f'Daily Rainfall in {village_name}')
    plt.xticks(rotation=45)

    
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width() / 2, height, f'{height:.1f}', 
                 ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig(f'{village_name}_rainfall.png')
    print(f"Chart saved as {village_name}_rainfall.png")



if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python dailyrain.py <village_name>")
        sys.exit(1)

    village = sys.argv[1]
    data = fetch_rainfall_data(village)
    plot_rainfall(data, village)
