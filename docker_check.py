import subprocess

result = subprocess.run(["docker", "ps"],
                        capture_output=True,
                        text=True)

print(result.stdout)

if result.stdout:
    print("Docker is running containers")
else:
    print("No running containers")
