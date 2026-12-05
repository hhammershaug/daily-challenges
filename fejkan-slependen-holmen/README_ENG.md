### Harald Hammershaug
* S374171 / S374171@oslomet.no

# Fekjan–Billingstad–Holmen–Slependen Traffic Simulation

Microscopic traffic simulation in **Aimsun Next** for the **Fekjan–Billingstad–Holmen–Slependen** road network in Asker during the morning rush hour (**06:00–09:00**), developed in the course **SMUA4200** at OsloMet (Project Group 7).

## Requirements & Files
* **Aimsun Next** (microsimulation)
* `Aimsun_Fekjan_Scenario_3.1-3.4.ang` (combined S1+S2 measures and demand growth `S3.1–S3.4`)

## How to Run the Simulation (`S3.1–S3.4`)
1. **Open the project file:** Open `Aimsun_Fekjan_Scenario_3.1-3.4.ang` in Aimsun Next and expand `SCENARIOS > SA` in the project menu on the right.
2. **Select sub-scenario:** Choose one of the four sub-scenarios with scaled traffic growth (`Factor` under `Traffic Demands`):
   * `Scenario 3.1: 100% Demand (Ref)` – Combined S1 + S2 measures at current demand (`25,973 veh`)
   * `Scenario 3.2: 110% Demand` – +10% traffic growth (`28,570 veh`)
   * `Scenario 3.3: 120% Demand` – +20% traffic growth (`31,168 veh`)
   * `Scenario 3.4: 110% + Bus Freq` – +10% traffic growth and 20% higher bus frequency (lines 250, 250E, 270)
3. **Run all 8 replications:** Expand `3.1 Micro SRC Experiment 4989`, select `Replication 4999` through `Replication 5059` (hold `Shift`), right-click, and choose **Run Batch Simulation**.
4. **Extract averages (KPIs):** Once the simulation is complete, right-click on `Average dagens sit` (`AVG`), select **Calculate Average**, and double-click to view delay, queue length, and accessibility/traffic flow.
