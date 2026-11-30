"""Small in-memory identity governance model."""
from dataclasses import dataclass, field

@dataclass
class Employee:
    role: str
    active: bool = True
    grants: set = field(default_factory=set)

class Directory:
    def __init__(self):
        self.users = {}
        self.pending = {}
        self.audit = []
        self.roles = {"analyst":{"reports.read"}, "engineer":{"repo.read","repo.write"}}
    def onboard(self, user, role):
        if user in self.users or role not in self.roles:
            raise ValueError("Invalid user or role")
        self.users[user] = Employee(role, grants=set(self.roles[role]))
        self.audit.append(("onboard",user,role))
    def request(self, user, permission):
        if not self.users[user].active or permission not in {"reports.export","repo.admin"}:
            raise ValueError("Invalid access request")
        key = len(self.audit)
        self.pending[key] = (user,permission)
        self.audit.append(("request",user,permission))
        return key
    def approve(self, key, reviewer):
        user, permission = self.pending[key]
        if reviewer == user or reviewer != "security-reviewer" or not self.users[user].active:
            raise PermissionError("Approval denied")
        del self.pending[key]
        self.users[user].grants.add(permission)
        self.audit.append(("approve",reviewer,user,permission))
    def transfer(self, user, role):
        if not self.users[user].active or role not in self.roles:
            raise ValueError("Invalid transfer")
        self.users[user].role = role
        self.users[user].grants = set(self.roles[role])
        self.pending = {k:v for k,v in self.pending.items() if v[0]!=user}
        self.audit.append(("transfer",user,role))
    def offboard(self,user):
        self.users[user].active = False
        self.users[user].grants.clear()
        self.pending = {k:v for k,v in self.pending.items() if v[0]!=user}
        self.audit.append(("offboard",user))

if __name__ == "__main__":
    d=Directory()
    d.onboard("demo","analyst")
    d.approve(d.request("demo","reports.export"),"security-reviewer")
    d.transfer("demo","engineer")
    d.offboard("demo")
    for entry in d.audit:
        print(entry)
