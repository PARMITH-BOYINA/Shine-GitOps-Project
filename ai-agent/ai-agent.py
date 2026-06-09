import os
import subprocess
from openai import OpenAI


def run_cmd(cmd):
    result = subprocess.run(
        cmd,
        shell=True,
        capture_output=True,
        text=True
    )
    return result.stdout


def get_userprofile_pod():
    pod = run_cmd(
        "kubectl get pods -n retail "
        "-l app=userprofile "
        "-o jsonpath='{.items[0].metadata.name}'"
    ).replace("'", "").strip()

    return pod


def get_pod_logs(pod):
    return run_cmd(
        f"kubectl logs {pod} -n retail --tail=100"
    )


def get_pod_description(pod):
    return run_cmd(
        f"kubectl describe pod {pod} -n retail"
    )


def get_cluster_events():
    return run_cmd(
        "kubectl get events -n retail "
        "--sort-by=.metadata.creationTimestamp"
    )


def analyze_with_ai(logs, details, events, scenario):

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise Exception(
            "OPENROUTER_API_KEY environment variable not found"
        )

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )

    prompt = f"""
You are a Senior Kubernetes Site Reliability Engineer.

Analyze the following Kubernetes application.

Scenario:
{scenario}

==================================================
POD LOGS
==================================================
{logs[:3000]}

==================================================
POD DETAILS
==================================================
{details[:3000]}

==================================================
CLUSTER EVENTS
==================================================
{events[:3000]}

Provide:

1. Root Cause
2. Impact
3. Remediation Steps
4. Prevention Measures
5. Severity (Low / Medium / High)

Keep the response concise and production-focused.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b:free",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    print("\n========================================")
    print(" AI Kubernetes Troubleshooting Agent")
    print("========================================\n")

    pod = get_userprofile_pod()

    if not pod:
        print("ERROR: No userprofile pod found.")
        exit(1)

    print(f"Target Pod: {pod}\n")

    print("Collecting logs...")
    logs = get_pod_logs(pod)

    print("Collecting pod details...")
    details = get_pod_description(pod)

    print("Collecting cluster events...")
    events = get_cluster_events()

    print("\nRunning AI Analysis...\n")

    report = analyze_with_ai(
        logs,
        details,
        events,
        "Investigate Kubernetes application health and identify operational risks."
    )

    print("========================================")
    print(" AI ANALYSIS REPORT")
    print("========================================\n")

    print(report)

    print("\n========================================")
    print(" END OF REPORT")
    print("========================================\n")
