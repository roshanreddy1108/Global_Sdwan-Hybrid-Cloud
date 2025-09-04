from nornir import InitNornir
from nornir_netmiko.tasks import netmiko_send_command

nr = InitNornir(config_file="config.yml")

def check_bgp(task):
    r = task.run(netmiko_send_command, command_string="show ip bgp summary")
    print(f"{task.host}: {r.result}")

nr.run(task=check_bgp)
