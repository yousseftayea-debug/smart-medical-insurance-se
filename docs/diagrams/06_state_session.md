# State Machine Diagram: User session

```mermaid
stateDiagram-v2
    [*] --> Guest
    Guest --> Registered : register (valid data)
    Guest --> Guest : register / log in fails
    Registered --> LoggedIn : log in (right password)
    Guest --> LoggedIn : log in (existing account)
    LoggedIn --> LoggedIn : estimate, compare, history, dashboard
    LoggedIn --> LoggedIn : change password
    LoggedIn --> Guest : log out
    LoggedIn --> Deleted : delete account (right password)
    Deleted --> [*]
```
