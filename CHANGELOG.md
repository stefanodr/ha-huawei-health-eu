# Changelog

## 1.0.15

- Removed the temporary diagnostic.

## 1.0.14

- Temporary diagnostic: reads oxygen, breathing and snoring data for four specific nights and stores them in a local Home Assistant state.

## 1.0.13

- Removed the temporary diagnostic.

## 1.0.12

- Fixed an error when saving the renewed access token.
- Activities shorter than 5 minutes are ignored; recent activities are listed as an attribute.
- Temporary diagnostic now covers yesterday and today (field names only).

## 1.0.11

- Continuous walks of 10 minutes or more now appear as activities.
- Temporary diagnostic: logs activity type codes and field names only.

## 1.0.10

- New sleep sensors: min and max SpO2, breathing rate (average, min, max), snoring.
- Removed the temporary diagnostic of 1.0.9. Sleep breathing results were not found.

## 1.0.9

Temporary diagnostic release.

- At startup it looks for sleep breathing data and writes only group codes and field names to the log (no values, dates or tokens).

## 1.0.8.2

First release, based on and7ey/huawei_health 1.0.8.

- European servers only.
- Italian translation.
- Fixed missing icons for "SpO2 during sleep" and "Last activity".

---

## 1.0.15 (italiano)

- Rimossa la diagnostica temporanea.

## 1.0.14 (italiano)

- Diagnostica temporanea: legge ossigeno, respiro e russamento di quattro notti e li salva in uno stato locale di Home Assistant.

## 1.0.13 (italiano)

- Rimossa la diagnostica temporanea.

## 1.0.12 (italiano)

- Corretto un errore nel salvataggio del token rinnovato.
- Ignorate le attività sotto i 5 minuti; le attività recenti sono elencate in un attributo.
- La diagnostica temporanea copre ieri e oggi (solo nomi dei campi).

## 1.0.11 (italiano)

- Le camminate continue di almeno 10 minuti ora compaiono come attività.
- Diagnostica temporanea: scrive nel registro solo codici dei tipi di attività e nomi dei campi.

## 1.0.10 (italiano)

- Nuovi sensori del sonno: SpO2 minima e massima, respiri al minuto (media, minimo, massimo), russamento.
- Rimossa la diagnostica temporanea della 1.0.9. L'esito del respiro nel sonno non è stato trovato.

## 1.0.9 (italiano)

Versione diagnostica temporanea.

- All'avvio cerca i dati sul respiro nel sonno e scrive nel registro solo i codici dei gruppi e i nomi dei campi (niente valori, date o token).

## 1.0.8.2 (italiano)

Prima versione, basata su and7ey/huawei_health 1.0.8.

- Solo server europei.
- Traduzione italiana.
- Corrette le icone mancanti di "SpO2 nel sonno" e "Ultimo allenamento".
