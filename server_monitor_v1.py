import datetime
import psutil

#获取当前时间和系统信息
def get_system_info():

    print("系统信息")
    print(f"当前时间:{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"操作系统:{psutil.sys.platform}")

#获取cpu信息
def get_cpu_info():
    cpu_percent=psutil.cpu_percent(interval=1)
    cpu_count=psutil.cpu_count()
    print(f"\n===cpu信息===")
    print(f"逻辑cpu数量:{cpu_count}")
    print(f"cpu使用率:{cpu_percent}%")
    return cpu_percent

#内存信息
def get_meory_info():
    memory=psutil.virtual_memory()
    print(f"\n===内存信息===")
    print(f"总内存:{memory.total/(1024**3):.2f}GB")
    print(f"已使用:{memory.used/(1024**3):.2f}GB")
    print(f"使用率:{memory.percent}%")
    return memory.percent

#磁盘信息
def get_disk_info():
    print(f"\n===磁盘信息===")
    for partition in psutil.disk_partitions():
        try:
            usage=psutil.disk_usage(partition.mountpoint)
            print(f"盘符：{partition.device}")
            print(f"  挂载点:{partition.mountpoint}")
            print(f"  总容量:{usage.total/(1024**3):.2f}GB")
            print(f"  已使用:{usage.used/(1024**3):.2f}GB({usage.percent}%)")
        except PermissionError:
            continue

#主
if __name__ =="__main__":
    print("基础信息检查")
    print("="*40)
    get_system_info()
    cpu_usage=get_cpu_info()
    memory_usage=get_meory_info()
    get_disk_info()
    print("\n检查完成!")
