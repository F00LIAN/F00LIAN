<div align="center">

# Julian Sotelo

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1200&color=00C2A8&center=true&vCenter=true&width=720&lines=Cloud+infrastructure+that+stays+up.;AI+that+ships+to+production.;Security+that+assumes+breach.;Apps+people+actually+open." alt="Cloud infrastructure that stays up. AI that ships to production. Security that assumes breach. Apps people actually open." />

**Cloud Infrastructure · AI/ML · Security Engineer**
*with app-dev chops and a soft spot for the edge*

![Azure](https://img.shields.io/badge/Azure-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![GCP](https://img.shields.io/badge/GCP-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Sentinel](https://img.shields.io/badge/Microsoft_Sentinel-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)
![React Native](https://img.shields.io/badge/React_Native-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Raspberry Pi](https://img.shields.io/badge/Raspberry_Pi-A22846?style=for-the-badge&logo=raspberrypi&logoColor=white)
![Flutter](https://img.shields.io/badge/Flutter-02569B?style=for-the-badge&logo=flutter&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions_CI%2FCD-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)
![Agentic AI](https://img.shields.io/badge/Agentic_AI-7B2FF7?style=for-the-badge)

</div>

---

## `$ whoami`

```text
julian@control-plane:~$ whoami
julian-sotelo  # cloud, ML & security engineer, plus full-stack app builder

julian@control-plane:~$ cat focus.conf
primary    = ["IaaS", "AI/ML", "Security"]
sub_layer  = "edge"            # unattended nodes, containers, telemetry
ships      = ["mobile apps", "APIs", "dashboards", "demos that survive live customers"]
mindset    = "assume breach, automate everything, measure the result"
```

I build **production ML pipelines, vector-search recommenders, secure cloud infrastructure and the apps on top of them**, across Azure, GCP, AWS and hybrid setups. By day I put this in front of customers as a sales engineer at Schneider Electric. By night it's repos.

---

## 🗺️ How I think: four planes, one edge

I split every system into planes. **Edge isn't a separate world. It's the far end of the infrastructure plane**, where the same cloud, container and security rules apply to a box in a closet instead of a VM in a region.

```mermaid
flowchart LR
    subgraph SEC["🛡️ Security plane<br/>assume breach"]
        direction TB
        S1["Microsoft Sentinel honeypot SOC"]
        S2["NSGs and protocol inspection"]
        S3["Active Directory identity"]
    end
    subgraph INFRA["☁️ Infrastructure plane<br/>IaaS"]
        direction TB
        A["Azure VMs and Docker"]
        G["GCP and hybrid"]
        subgraph EDGE["🛰️ Edge sub-layer"]
            direction TB
            P["Raspberry Pi nodes<br/>systemd automation"]
        end
    end
    subgraph AI["🧠 Intelligence plane<br/>AI/ML"]
        direction TB
        FND["Foundations: train/test split,<br/>cross-validation, bias-variance,<br/>evaluation metrics"]
        subgraph SUP["Supervised"]
            direction TB
            C["Classification<br/>cardiovascular drug classifier"]
            R["Regression<br/>real estate transactions"]
        end
        subgraph UNS["Unsupervised"]
            direction TB
            K["Clustering<br/>customer segmentation"]
        end
        subgraph SEQ["Sequence and language"]
            direction TB
            F["Forecasting<br/>METAR and RNNs"]
            N["NLP<br/>sentiment and embeddings"]
            V["Vector-search recommenders"]
        end
    end
    subgraph APP["📱 Experience plane<br/>apps"]
        direction TB
        X1["React Native mobile"]
        X2["APIs and CRM"]
    end
    SEC --> INFRA --> AI --> APP
```

---

## ☁️ Plane 1: Infrastructure (IaaS)

Spinning up real machines, wiring them together, and making them behave without me watching.

| Project | What it shows |
|---|---|
| [Active Directory on Azure VMs](https://github.com/F00LIAN/configure-ad) | On-premises-style Active Directory built inside Azure virtual machines: domain, identity and the plumbing underneath |
| [NSGs and network protocols](https://github.com/F00LIAN/azure-network-protocols) | Network Security Groups in Azure plus hands-on inspection of the protocols crossing them |
| **Docker demo environments on Azure** *(field work, private)* | Docker containers configured on Azure VM instances, accessed over key-based login, so a live customer demo runs on real data |

### 🛰️ Sub-layer: Edge

A node nobody is watching has to patch itself, phone home and write down what it saw. These three Raspberry Pi repos are that loop, built piece by piece with `systemd`:

| Edge pattern | Repo |
|---|---|
| **Self-maintaining node**: automated system updates | [raspberrypi-systemd-automation-setup](https://github.com/F00LIAN/raspberrypi-systemd-automation-setup) |
| **Telemetry intake**: scheduled, automated API calls | [raspberrypi-streamlined-api-calls](https://github.com/F00LIAN/raspberrypi-streamlined-api-calls) |
| **Local persistence**: automated database updates | [raspberrypi-wrapping-up-systemd-service](https://github.com/F00LIAN/raspberrypi-wrapping-up-systemd-service) |

<details>
<summary><b>🚧 On the bench (planned, not shipped yet)</b></summary>

- Edge AI inference node: a containerized model on a Pi, publishing results over MQTT
- Compose vs. lightweight Kubernetes (k3s) on the same hardware, with notes on when each wins
- Fleet rollout simulation: staged updates across many virtual nodes with rollback

</details>

---

## 🧠 Plane 2: Intelligence (AI/ML)

Models that leave the notebook: recommenders, forecasters and data products people actually use.

**Recommendation and NLP**

| Project | What it is |
|---|---|
| [EateryAI mobile app showcase](https://github.com/F00LIAN/eatery-mobile-app-showcase) | AI nutrition and meal recommendation platform, in production as a mobile app |
| [Recipe Recommender System](https://github.com/F00LIAN/Recipe-Recommender-System) | NLP recommender built on embedded vector search |
| [EateryAI restaurant meal recommender](https://github.com/F00LIAN/Recipe-Recommender-System) | Vector-search recommendations applied to restaurant menus |
| [Traba: AI-tailored job search](https://github.com/F00LIAN/traba-frontend) ([API](https://github.com/F00LIAN/traba-api)) | Matches job seekers to roles and connects them with HR contacts |

**Forecasting and data products**

| Project | What it is |
|---|---|
| [Aviation METAR forecasting](https://github.com/F00LIAN/Aviation-METAR-Forecasting) | End-to-end weather forecasting project built on aviation METAR data |
| [Stock market forecaster (RNNs)](https://github.com/F00LIAN/stockForecaster) | Deep-learning time-series forecasting with recurrent networks |
| [Land pricing and acquisition dashboard](https://github.com/F00LIAN/nhs_data_frontend/tree/main) | Residential land pricing data turned into a decision dashboard |
| [Lancaster land feasibility analysis](https://drive.google.com/file/d/1fQdWs5vOd7e91-xgVRszChxEUqSJC94o/view?usp=drive_link) | Geospatial investment analysis from a real consulting engagement at Region Intelligence |
| Option pricing and volatility dashboard | Real-time Streamlit dashboard |
| [Cincinnati Reds 2024 hackathon](https://github.com/F00LIAN/Reds_Pitching_Hackathon_Team_Mendoza_Line) | Pitching analytics, built with Team Mendoza Line |

---

## 🛡️ Plane 3: Security

Security isn't a layer I add at the end. It's the plane that touches all the others.

| Project | What it shows |
|---|---|
| [Microsoft Sentinel HomeLab SOC honeypot](https://github.com/F00LIAN/honeypot-microsoft-sentinel) | A deliberately exposed machine feeding a cloud SIEM, so you can watch real attack traffic and build detection around it |
| [NSGs and protocol inspection](https://github.com/F00LIAN/azure-network-protocols) | Controlling what's allowed through, and verifying it at the packet level |
| [Active Directory in Azure](https://github.com/F00LIAN/configure-ad) | Identity, the control that most breaches eventually come back to |

---

## 📱 Plane 4: Experience (app development)

The part where infrastructure and models become something a person can tap.

| Project | What it is |
|---|---|
| [EateryAI mobile app](https://github.com/F00LIAN/eatery-mobile-app-showcase) | React Native app, from recommendation backend to the screen in your hand |
| [Schneider Electric: SE BizDev feedback recorder](https://github.com/F00LIAN/se_bizdev_app) | Feedback recorder app for business development in the field |
| [Traba frontend](https://github.com/F00LIAN/traba-frontend) and [backend](https://github.com/F00LIAN/traba-api) | Full-stack job-matching product |
| [EateryAI restaurant B2B CRM](https://github.com/F00LIAN/nhs_data_extraction) | CRM for restaurant partners |
| [Newhomesource price crawler](https://github.com/F00LIAN/nhs_data_extraction) and [food nutrition scraper](https://github.com/F00LIAN/food_nutrition_org_scraper) | Data-acquisition crawlers that feed the pipelines above |

---

## 📜 Release notes (career)

```text
v1.0  Octane Venture Capital
      ML that predicts capital-raising success. Covered by the Orange County Business Journal.
      Live demo that helped close six enterprise clients.

v2.0  Region Intelligence AI
      Data solutions consulting: geospatial land feasibility, pricing and acquisition dashboards.

v3.0  Schneider Electric
      Sales engineer. Docker demo environments on Azure, 150+ technical presentations,
      200+ pre-sales engagements. Shipped internal tooling for the field team.
```

---

## 🏆 Recognition

- **Best Capstone Visualization, UC Irvine 2023:** [Tableau video](https://youtu.be/oKuI605eEZc)
- **Orange County Business Journal:** [ML news recognition for Octane OC](https://www.ocbj.com/oc-homepage/ai-program-predicts-capital-raising-success/)

## ✅ Credentials

- **M.S. Business Analytics, UC Irvine:** [credential](https://drive.google.com/file/d/11Hx3tvXvxoibctzkTfcIotJyLH2Br4jB/view?usp=drive_link)
- **B.S., Cal State:** [credential](https://drive.google.com/file/d/1NDzGqtUum1jNkH5u3Zr6XHSNVOOs1G_x/view?usp=sharing)
- **Course Careers, Information Technology:** [credential](https://drive.google.com/file/d/1KvoX-IVTI57I1z8oMuC7pKlJ9rcLBCcH/view?usp=drive_link)
- **Data Science Process Alliance (DSPA):** [credential](https://courses.datascience-pm.com/evidence-page/?bg=4703&eid=592&uid=467)

---

<details>
<summary><b>🗄️ Archive: analytics, R/SPSS and IT help desk</b></summary>

**R projects**
- [Auto manufacturer customer segmentation (clustering)](https://github.com/F00LIAN/Auto-Manufacturer-Customer-Segmentation-With-R)
- [Regression analysis on real estate transactions](https://github.com/F00LIAN/Real-Estate-Regression-Analysis-Using-R)
- [Visualizing time series data](https://github.com/F00LIAN/Visualizing-Data-With-R)
- [Delta Airlines text cleaning and sentiment analysis](https://github.com/F00LIAN/Delta-Airlines-Text-Analysis-With-R)

**SPSS**
- [Cardiovascular unknown drug classification](https://github.com/F00LIAN/Cardiovascular-Drug-Classification-With-SPSS)

**Help desk and ITSM (osTicket)**
- [Prerequisites and installation](https://github.com/F00LIAN/osticket-prereqs)
- [Post-installation configuration](https://github.com/F00LIAN/osticket-post-install-config)
- [Ticket lifecycle examples](https://github.com/F00LIAN/osticket-ticket-lifecycle)

</details>

---

<div align="center">

### 📡 Building at the edge of cloud, AI and security? Say hi.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Julian_Sotelo-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/julian-sotelo-553252173/)

</div>

