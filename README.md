 Global SD-WAN & Hybrid Cloud Deployment (Netflix-Style Lab)

This project is my take on how big players like Netflix or Google could scale SD-WAN across dozens of global sites.
It’s more than just a lab I designed it to look and feel like a real production setup, with multiple vendors, automation at every layer, and built-in fault tolerance.

 What’s Inside

Here’s what this repo actually does:

Terraform provisions AWS VPCs and Azure VNets, then wires them together with VPN gateways.

Cisco Viptela (vManage, vSmart) simulates 50+ branch sites under centralized control.

Palo Alto Firewalls lock down hub sites with security policies.

Ansible, Python (Netmiko, Nornir) push configs, validate routing tables, and check tunnel health.

GitHub Actions keeps everything in CI/CD every config change runs linting, dry runs, and test deploys.

Prometheus, Grafana provide live dashboards so I can see VPN health, routing stability, and performance metrics.

Quick Start

If you want to try it out locally:

git clone https://github.com/yourname/global-sdwan-hybrid-cloud.git
cd global-sdwan-hybrid-cloud/terraform
terraform init
terraform apply

Why I Built This

I wanted something that goes beyond a “hello world” network lab.
This setup brings together the kind of patterns hiring managers see in real enterprise networks:

Multi cloud environments (AWS, Azure)

Multi vendor gear (Cisco, Palo Alto)

Full automation pipeline (Terraform → Ansible → Python)

CI/CD baked in

Monitoring as a first-class citizen

It’s the kind of project that shows I can design, build, and run networks the way they’re done at scale  not just click through GUIs.

 Note: This repo doesn’t contain actual Netflix configs. It’s a blueprint designed to showcase the mindset, tooling, and workflow you’d see in a production-scale deployment.
