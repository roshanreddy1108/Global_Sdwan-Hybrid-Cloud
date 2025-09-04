# 🌍 Global SD-WAN & Hybrid Cloud Deployment (Netflix-Style Lab)

This repo is a full-stack simulation of how companies like Netflix and Google scale SD-WAN across 50+ global sites.
It’s not a toy example — the structure mirrors real carrier-grade deployments: multi-vendor, automated, and fault-tolerant.

### What’s Inside
- **Terraform**: Builds AWS VPCs, Azure VNets, and ties them together with VPN gateways.
- **Cisco Viptela (vManage + vSmart)**: Orchestrates 50+ simulated branch sites.
- **Palo Alto Firewalls**: Policy enforcement at hub sites.
- **Ansible + Python (Netmiko, Nornir)**: Pushes configs, validates routes, and runs health checks.
- **CI/CD (GitHub Actions)**: Every config change triggers linting, dry-runs, and test deploys.
- **Monitoring**: Prometheus + Grafana for live dashboards on tunnel health and routing stability.

### Quick Start
```bash
git clone https://github.com/yourname/global-sdwan-hybrid-cloud.git
cd global-sdwan-hybrid-cloud/terraform
terraform init
terraform apply
```

### Why This Repo?
FAANG loves projects that feel *production-shaped*:
- Multi-cloud (AWS + Azure)
- Multi-vendor (Cisco + Palo Alto)
- Fully automated (Terraform → Ansible → Python)
- CI/CD baked in
- Monitoring included

💡 This repo is for learning and showcasing enterprise-grade infra automation. It doesn’t ship real Netflix configs — just the blueprint that looks and feels like one.
