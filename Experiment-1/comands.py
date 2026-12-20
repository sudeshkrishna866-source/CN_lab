import subprocess

commands = [
    "ipconfig",
    "ipconfig /all",
    "ping 127.0.0.1",
    "ping 192.168.1.1",
    "ping 8.8.8.8",
    "nslookup google.com",
    "tracert google.com",
    "getmac",
]

for cmd in commands:
    print("=" * 60)
    print(f"RUNNING: {cmd}")
    print("=" * 60)

    # Run the command and capture both standard output and errors
    result = subprocess.run(
        cmd,
        shell=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )

    print(result.stdout)
