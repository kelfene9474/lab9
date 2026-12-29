import subprocess
import datetime
import glob

mysqldump = glob.glob(r"C:\Program Files\MySQL\**\mysqldump.exe", recursive=True)[0]

ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"dump_unniversite_{ts}.sql"
subprocess.run([
    mysqldump, "-u", "root", "-pelfene2007",
    "--routines", "--triggers", "unniversite",
    "-r", filename
])
print("Backup saved to", filename)