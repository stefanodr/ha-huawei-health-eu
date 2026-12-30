# Huawei Health EU per Home Assistant

[English](README.md)

Integrazione Home Assistant non ufficiale che legge i dati di Huawei Salute (passi, battito, sonno, stress, allenamenti) dal cloud dell'app, **usando solo i server europei**.

È una versione modificata di [and7ey/huawei_health](https://github.com/and7ey/huawei_health) (licenza MIT).

> **Attenzione.** Non è un'API ufficiale Huawei: l'integrazione accede presentandosi come l'app Huawei Salute. Può smettere di funzionare in qualsiasi momento e dà a questo codice accesso ai tuoi dati sanitari. Non è un dispositivo medico.

## Differenze dall'originale

- Richieste di dati e token solo verso i server europei, senza ripiego su altre regioni.
- Traduzione italiana.
- Corrette due icone mancanti.

La pagina di accesso è quella generale di Huawei (`oauth-login.cloud.huawei.com`).

## Installazione

1. Apri **HACS → ⋮ → Repository personalizzati**.
2. Aggiungi `https://github.com/stefanodr/ha-huawei-health-eu`, tipo **Integrazione**.
3. Cerca **Huawei Health EU** e scaricala.
4. Riavvia Home Assistant.

Usa lo stesso dominio (`huawei_health`) dell'originale: se ne può installare una sola.

## Configurazione (da PC)

1. **Impostazioni → Dispositivi e servizi → Aggiungi integrazione → Huawei Health**.
2. Apri il link mostrato e accedi con il tuo HUAWEI ID.
3. Premi **F12**, poi **Ctrl+Shift+M** (vista smartphone) e ricarica.
4. Negli strumenti di sviluppo apri **Rete**, spunta **Conserva log** e consenti l'accesso.
5. Premi **Ctrl+F** nel pannello Rete, cerca `hms://` e copia l'intero indirizzo `hms://redirect_url?code=...` (di solito nell'intestazione `Location`).
6. In Home Assistant premi **Invia** e incollalo.

Il codice vale una volta sola e scade dopo pochi minuti. Non condividerlo. L'accesso va rifatto ogni 180 giorni.

## Note

- L'orologio deve prima sincronizzarsi con Huawei Salute.
- "SpO2 nel sonno" è solo la media della notte: le misure manuali non compaiono.
- L'esito delle apnee notturne non viene letto.
