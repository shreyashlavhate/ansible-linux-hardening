import subprocess

def check_compliance(container_name):
    print(f"🔍 Scanning {container_name} for CIS Benchmark compliance...\n")
    
    checks = [
        {"name": "SSH Root Login Disabled", "command": f"docker exec {container_name} grep '^PermitRootLogin no' /etc/ssh/sshd_config", "expected": "PermitRootLogin no"},
        {"name": "Password Length >= 12", "command": f"docker exec {container_name} grep '^minlen = 12' /etc/security/pwquality.conf", "expected": "minlen = 12"}
    ]
    
    passed = 0
    for check in checks:
        result = subprocess.run(check["command"], shell=True, capture_output=True, text=True)
        if check["expected"] in result.stdout:
            print(f"✅ PASS: {check['name']}")
            passed += 1
        else:
            print(f"❌ FAIL: {check['name']} (Configuration drift detected!)")
            
    print(f"\n📊 Final Score: {passed}/{len(checks)} checks passed.")
    if passed == len(checks):
        print("🏆 Server is fully hardened and compliant.")
    else:
        print("⚠️ Server is NOT fully compliant. Re-run Ansible playbook.")

if __name__ == "__main__":
    check_compliance("hardened-server")