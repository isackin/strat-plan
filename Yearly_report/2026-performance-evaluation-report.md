# Project Evaluation Report

**Projects:** NMP / CONNSIGHT  
**Reporting Period:** October 2025 — November 2026

---

## NMP

**Role:** Frontend Developer

### Module Delivery 

```mermaid
pie showData
    "Sketching" : 20
    "Development" : 60
    "Code Review & QA" : 20
```



### Version Control & Backup

```mermaid
pie showData
    "GitHub" : 90
    "NAS" : 10
```




### Post Development

```mermaid
pie showData
    "Approve" : 60
    "Change of Plans" : 30
    "Complaints Below" : 10
```


### Delivery & Revision Flow

```mermaid
flowchart LR
    A[Development] --> B[Meeting & Review]
    B --> C{Change of Plan?}
    C -->|Yes| D[Revise ]
    D --> A
    C -->|No| E[Proceed]

    style A fill:#172536,stroke:#65D1C2,color:#FFFFFF
    style B fill:#172536,stroke:#65D1C2,color:#FFFFFF
    style C fill:#172536,stroke:#E3B461,color:#FFFFFF
    style D fill:#3B2025,stroke:#F87171,color:#FFFFFF
    style E fill:#18392B,stroke:#B6F564,color:#FFFFFF
```

### Recovery Days After Revisions

Recovery time after revisions base on the  **severity of the issue** (Example: E-Library):

- **Minimum:** 5 minutes
- **Maximum:** 1 week

```mermaid
xychart-beta
    x-axis ["Trivial (5 min)", "Minor (1 hr)", "Moderate (1 day)", "Major (1 week)"]
    y-axis "Recovery Time (days)" 0 --> 7
    bar [0.0035, 0.0417, 1, 7]
```



## NMP — Delivery Factors

| Strengths | Challenges | Actions Taken |
|---|---|---|
| Adaptable Team Player | Dev Shortage  | Workload Redistribution |
| Determined Problem Solver | Flawed Estimation | Schedule Replanning |
| Ability to Work Under Pressure | Behind Timeline | Continuous Improvement |


### NMP — Project Status

| Evaluation | Status |
|---|---|
| Was the project timeline met? | 🔴 NO |
| Were the TOR requirements met? | 🟢 YES |
| Was my role fulfilled? | 🟢 YES |

---

# 2. CONNSIGHT Project Timeline

### Research Breakdown

```mermaid
pie showData
    "Vendor Documentation" : 35
    "API References" : 25
    "Online Tutorials" : 20
    "Hands-On Lab Testing" : 20
```

### Vendor Integration Coverage

```mermaid
pie showData
    "FortiGate" : 70
    "Omada" : 20
    "Sangfor" : 10
```

### Non-Code Deliverables


| Outside TOR | In product |
|---|---|
| Marketing landing | `/`, `components/landing/` |
| Multi-tenant control panel | `/admin/control` (clients / Enter CONNSIGHT) |
| Sangfor edge | Sangfor adapters, DHCP/DNS/address panels |
| Omada + other lab vendors | Omada controllers; Cisco / Ruijie / Huawei / MikroTik / SNMP lab providers |
| Public operator docs | `/docs` console-fidelity manual |
| SaaS register / invite | Self-serve register, invites, Google sign-in |
| Billing / Stripe plans | Plans, entitlements, Stripe billing |
| Terms / privacy | `/terms`, `/privacy` |

```mermaid
pie showData
    "Public Docs Manual" : 64
    "Sangfor Edge" : 12
    "Other Lab Vendors" : 7
    "Register / Invite" : 5
    "Billing / Stripe" : 4
    "Omada Controller" : 3
    "Marketing Landing" : 3
    "Control Panel" : 2
```

---

## CONNSIGHT — Delivery Factors

| Strengths | Challenges | Actions Taken |
|---|---|---|
| Willingness to Learn | Limited Networking Knowledge | Self-Study and Research |
| Technical Adaptability | Lack of Technical Training | Online Tutorials and Learning |
| Strong Problem-Solving Skills | Unfamiliar Network Infrastructure | Studying Vendor Documentation |
| Commitment to Delivery | Limited Development Time | Continuous Testing and Improvement |

### CONNSIGHT — Project Status

| Evaluation | Status |
|---|---|
| Was the project timeline met? | 🟢 YES |
| Were the TOR requirements met? | 🟢 YES |
| Was my role fulfilled? | 🟢 YES |

---

# 3. SWOT Analysis  NMP & CONNSIGHT

### Strengths
- Adaptable, willing to learn, strong problem-solving
- Roles fulfilled on both projects
- CONNSIGHT delivered on timeline

### Weaknesses
- Limited networking knowledge and training
- Frequent change of plan and revision recovery (NMP)

### Opportunities
- Vendor docs / APIs and self-directed learning
- Continuous improvement and schedule replanning

### Threats
- Features beyond TOR
- IPFIX storage pressure
