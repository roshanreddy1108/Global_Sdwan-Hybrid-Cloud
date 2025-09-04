from netmiko import ConnectHandler

device = {
    'device_type': 'cisco_ios',
    'ip': '3.3.3.3',
    'username': 'admin',
    'password': 'password',
}

cmds = [
    'show ip int brief',
    'show ip route',
]

with ConnectHandler(**device) as conn:
    for cmd in cmds:
        output = conn.send_command(cmd)
        print(f"\n## {cmd} ##\n{output}")
