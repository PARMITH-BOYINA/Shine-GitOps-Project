print("\n" + "=" * 90)
print("          AIOPS COMPARISON REPORT")
print("=" * 90)

headers = [
    "Capability",
    "Traditional Operations",
    "AI-Powered Operations"
]

data = [
    [
        "Monitoring",
        "Manual Dashboard Checks",
        "Datadog Real-Time Monitoring"
    ],
    [
        "Log Analysis",
        "kubectl logs Investigation",
        "AI Agent Log Analysis"
    ],
    [
        "Event Correlation",
        "Manual Correlation",
        "Automatic Event Correlation"
    ],
    [
        "Root Cause Analysis",
        "Engineer Investigation",
        "AI Generated RCA"
    ],
    [
        "Deployment Validation",
        "Manual Verification",
        "AI Assisted Validation"
    ],
    [
        "Rollback Decisions",
        "Human Driven",
        "AI Assisted Recommendations"
    ],
    [
        "Alert Investigation",
        "Reactive",
        "Proactive"
    ],
    [
        "Troubleshooting Time",
        "15-30 Minutes",
        "1-5 Minutes"
    ],
    [
        "Knowledge Dependency",
        "Senior Engineer Required",
        "AI Assisted Guidance"
    ],
    [
        "GitOps Visibility",
        "Limited",
        "ArgoCD + AI Insights"
    ],
]

print(
    f"\n{headers[0]:<30}"
    f"{headers[1]:<30}"
    f"{headers[2]:<30}"
)

print("-" * 90)

for row in data:
    print(
        f"{row[0]:<30}"
        f"{row[1]:<30}"
        f"{row[2]:<30}"
    )

print("\n" + "=" * 90)

print("\nPROJECT AIOPS STACK\n")

stack = [
    "Amazon EKS",
    "Helm",
    "ArgoCD",
    "Argo Rollouts",
    "Datadog",
    "OpenRouter AI Agent",
    "GitHub",
    "GitOps Workflow"
]

for component in stack:
    print(f"✓ {component}")

print("\n" + "=" * 90)

print("\nBUSINESS IMPACT\n")

print("• Faster Incident Resolution")
print("• Reduced Mean Time To Recovery (MTTR)")
print("• Improved Deployment Reliability")
print("• Automated Root Cause Analysis")
print("• Better Kubernetes Observability")
print("• Improved Developer Productivity")

print("\n" + "=" * 90)
