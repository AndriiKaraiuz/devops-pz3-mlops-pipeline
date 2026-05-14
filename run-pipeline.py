import subprocess


def run_command(command):
    print(f"\nRunning: {command}")
    subprocess.run(command, shell=True, check=True)


if __name__ == "__main__":
    run_command("python pipeline.py")
    run_command("kubectl apply -f mlops-job.yaml")
    run_command("kubectl get jobs")
    run_command("kubectl get pods")