import asyncio
import random
import time


async def fetch_data(url: str, delay: float) -> str:
    """Simulate fetching data from a URL with a delay."""
    print(f"เริ่มดึงข้อมูลจาก {url}")
    await asyncio.sleep(delay)
    data = f"ข้อมูลจาก {url} (ใช้เวลา {delay:.1f} วินาที)"
    print(f"เสร็จสิ้นการดึงข้อมูลจาก {url}")
    return data


async def process_data(data: str) -> str:
    """Simulate processing data."""
    print(f"กำลังประมวลผล: {data}")
    await asyncio.sleep(0.5)
    processed = f"ประมวลผลแล้ว: {data}"
    print(f"เสร็จสิ้นการประมวลผล")
    return processed


async def main():
    """Main function demonstrating asyncio concepts."""
    print("=== Asyncio Demo เริ่มต้น ===")
    start_time = time.time()
    
    # สร้างรายการ URLs ที่จะดึงข้อมูล
    urls = [
        ("https://api.example.com/users", 2.0),
        ("https://api.example.com/posts", 1.5),
        ("https://api.example.com/comments", 1.0),
    ]
    
    # สร้าง tasks สำหรับดึงข้อมูลแบบ parallel
    fetch_tasks = [fetch_data(url, delay) for url, delay in urls]
    
    print("\n1. ดึงข้อมูลจากหลายแหล่งพร้อมกัน (concurrent):")
    results = await asyncio.gather(*fetch_tasks)
    
    print("\n2. ประมวลผลข้อมูลที่ได้รับ:")
    # ประมวลผลข้อมูลแบบ sequential
    for result in results:
        processed = await process_data(result)
        print(f"  - {processed}")
    
    end_time = time.time()
    print(f"\n=== เสร็จสิ้น (ใช้เวลาทั้งหมด {end_time - start_time:.2f} วินาที) ===")
    
    # แสดงความแตกต่างระหว่าง async และ sync
    print("\n=== เปรียบเทียบกับการทำงานแบบ synchronous ===")
    sync_start = time.time()
    for url, delay in urls:
        # จำลองการทำงานแบบ sync
        time.sleep(delay)
        print(f"Sync: ดึงข้อมูลจาก {url} เสร็จ")
    sync_end = time.time()
    print(f"Sync ใช้เวลาทั้งหมด {sync_end - sync_start:.2f} วินาที")


if __name__ == "__main__":
    asyncio.run(main())
