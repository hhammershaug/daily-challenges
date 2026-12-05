### Harald Hammershaug
* S374171 / S374171@oslomet.no

# Fekjan–Billingstad–Holmen–Slependen Traffic Simulation

Mikroskopisk trafikksimulering i **Aimsun Next** for vegnettet **Fekjan–Billingstad–Holmen–Slependen** i Asker i morgenrushet (**06:00–09:00**), utviklet i emnet **SMUA4200** ved OsloMet (Prosjektgruppe 7).

## Krav & Filer
* **Aimsun Next** (mikrosimulering)
* `Aimsun_Fekjan_Scenario_3.1-3.4.ang` (kombinerte S1+S2-tiltak og etterspørselsvekst `S3.1–S3.4`)

## Slik kjører du simuleringen (`S3.1–S3.4`)

1. **Åpne prosjektfilen:** Åpne `Aimsun_Fekjan_Scenario_3.1-3.4.ang` i Aimsun Next og utvid `SCENARIOS > SA` i prosjektmenyen til høyre.
2. **Velg delscenario:** Velg ett av de fire delscenarioene med skalert trafikkvekst (`Factor` under `Traffic Demands`):
   * `Scenario 3.1: 100% Demand (Ref)` – Kombinert S1 + S2-tiltak ved dagens etterspørsel (`25 973 kjt`)
   * `Scenario 3.2: 110% Demand` – +10 % trafikkvekst (`28 570 kjt`)
   * `Scenario 3.3: 120% Demand` – +20 % trafikkvekst (`31 168 kjt`)
   * `Scenario 3.4: 110% + Bus Freq` – +10 % trafikkvekst og 20 % høyere bussfrekvens (linje 250, 250E, 270)
3. **Kjør alle 8 replikasjoner:** Utvid `3.1 Micro SRC Experiment 4989`, marker `Replication 4999` til `Replication 5059` (hold inne `Shift`), høyreklikk og velg **Run Batch Simulation**.
4. **Hent ut gjennomsnitt (KPI):** Når simuleringen er ferdig, høyreklikk på `Average dagens sit` (`AVG`), velg **Calculate Average**, og dobbeltklikk for å lese av forsinkelse, kølengde og fremkommelighet.
