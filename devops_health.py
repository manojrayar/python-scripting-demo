import shutil
import subprocess
import sys

def check_disk():
    total, used, free = shutil.disk_usage("/")
    return free // (2**30)

def check_docker():
    result = subprocess.run(["docker", "ps"],
                            capture_output=True,
                            text=True)
    return result.stdout

def main():
    free_space = check_disk()
    docker_output = check_docker()

    print("Free Disk:", free_space, "GB")
    print("Running Containers:")
    print(docker_output)

    if free_space < 2:
        print("Low disk space!")
        sys.exit(1)

main()
