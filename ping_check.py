import os
import time

# Function to check server status
def check_server_status():
    source_file = "servers.txt"
    log_file = "error_logs.txt"

    # Check if the source file exists
    if not os.path.exists(source_file):
        print(f"ERROR: {source_file} not found!")
        return

    # Read server list from file
    with open(source_file, "r") as file:
        servers = [line.strip() for line in file.readlines() if line.strip()]

    print(f"\n--- Monitoring {len(servers)} Servers ---")
    
    for server in servers:
        # -c 1: send 1 packet, -W 1: wait 1 second
        response = os.system(f"ping -c 1 -W 1 {server} > /dev/null 2>&1")
        
        current_time = time.strftime('%Y-%m-%d %H:%M:%S')

        if response == 0:
            print(f"✅ {server} : UP (Online)")
        else:
            print(f"❌ {server} : DOWN (Offline)")
            # Write to log file if server is down
            with open(log_file, "a") as log:
                log.write(f"[{current_time}] CRITICAL: {server} is unreachable!\n")

# Main execution loop
try:
    while True:
        check_server_status()
        print("\nNext check in 10 seconds... (Press CTRL+C to stop)")
        time.sleep(10)
except KeyboardInterrupt:
    print("\nMonitoring stopped by user. Goodbye!")