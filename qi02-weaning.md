# Indicator 02

## Title

Weaning from mechanical ventilation.


## ID

02


## Short Name

02-weaning


## Description

The duration of mechanical ventilation should be as short as possible.
Daily spontaneous breathing trial seem to be important for a fast weaning.


## Justification



## Measuring Score

Ratio.


## Measuring Type

Process.


## Stratification

None.


## Definitions

There is not a international definition of spontaneous breathing trial.

We expect a "Trial of spontaneous breathing" entry.


## Mapping

**Notes:**
* Identify intensive care episodes using the concept [Intensive Care (32037)](https://athena.ohdsi.org/search-terms/terms/32037).
  See [INDICATE Mapping recommendations](https://indicate-eu.github.io/data-dictionary/#/mapping-recommendations).
  In CDM, ICU stays should be represented as a [`VISIT_OCCURRENCE`](https://ohdsi.github.io/CommonDataModel/cdm54.html#visit_occurrence) with `visit_type_concept_id = 32037`.

<!-- inject:Intubation tube|Extubation|Endotracheal intubation|Invasive mechanical ventilation|Trial of spontaneous breathing -->
| Priority | Concept ID                                                       | Descendants | Vocabulary | Concept Name                             | Concept Code | DD Concept Set                                                                                                      |
|---       |---                                                               |---          |---         |---                                       |---           |---                                                                                                                  |
|          | [45758564](https://athena.ohdsi.org/search-terms/terms/45758564) | no          | SNOMED     | Antimicrobial endotracheal tube          | 463327000    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4149922](https://athena.ohdsi.org/search-terms/terms/4149922)   | no          | SNOMED     | Armored endotracheal tube                | 309801005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [45761574](https://athena.ohdsi.org/search-terms/terms/45761574) | no          | SNOMED     | Cuff-suction endotracheal tube           | 467766005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [45767499](https://athena.ohdsi.org/search-terms/terms/45767499) | no          | SNOMED     | Electromyographic endotracheal tube      | 704923004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4097216](https://athena.ohdsi.org/search-terms/terms/4097216)   | no          | SNOMED     | Endotracheal tube                        | 26412008     | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4327418](https://athena.ohdsi.org/search-terms/terms/4327418)   | no          | SNOMED     | Endotracheal tube with bronchial blocker | 430553000    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [40486643](https://athena.ohdsi.org/search-terms/terms/40486643) | no          | SNOMED     | Endotracheal tube with directional tip   | 449298004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [1076472](https://athena.ohdsi.org/search-terms/terms/1076472)   | no          | SNOMED     | Fenestrated tracheostomy tube            | 1343696006   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [45773232](https://athena.ohdsi.org/search-terms/terms/45773232) | no          | SNOMED     | High-frequency ventilation endotracheal… | 700604003    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [45772047](https://athena.ohdsi.org/search-terms/terms/45772047) | no          | SNOMED     | Laryngectomy tube                        | 470610002    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [36713922](https://athena.ohdsi.org/search-terms/terms/36713922) | no          | SNOMED     | Laryngectomy tube, non-sterile           | 718933007    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [45763195](https://athena.ohdsi.org/search-terms/terms/45763195) | no          | SNOMED     | Laser-resistant endotracheal tube        | 470227004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4224877](https://athena.ohdsi.org/search-terms/terms/4224877)   | no          | SNOMED     | Magill type endotracheal tube            | 420673005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4223308](https://athena.ohdsi.org/search-terms/terms/4223308)   | no          | SNOMED     | Magill type nasal endotracheal tube      | 420855005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4222389](https://athena.ohdsi.org/search-terms/terms/4222389)   | no          | SNOMED     | Magill type oral endotracheal tube       | 420344001    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4148970](https://athena.ohdsi.org/search-terms/terms/4148970)   | no          | SNOMED     | Nasal RAE endotracheal tube              | 309805001    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [1076494](https://athena.ohdsi.org/search-terms/terms/1076494)   | no          | SNOMED     | Non-fenestrated tracheostomy tube        | 1344664005   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [45758602](https://athena.ohdsi.org/search-terms/terms/45758602) | no          | SNOMED     | Operative tracheostomy tube              | 463384005    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [4148969](https://athena.ohdsi.org/search-terms/terms/4148969)   | no          | SNOMED     | Oral RAE endotracheal tube               | 309804002    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4148025](https://athena.ohdsi.org/search-terms/terms/4148025)   | no          | SNOMED     | Oxford endotracheal tube                 | 309803008    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [37162306](https://athena.ohdsi.org/search-terms/terms/37162306) | no          | SNOMED     | Oxygen insufflation endotracheal tube    | 1187321001   | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4225181](https://athena.ohdsi.org/search-terms/terms/4225181)   | no          | SNOMED     | Preformed endotracheal tube              | 420977008    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [4149923](https://athena.ohdsi.org/search-terms/terms/4149923)   | no          | SNOMED     | RAE endotracheal tube                    | 309802003    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|          | [45760063](https://athena.ohdsi.org/search-terms/terms/45760063) | no          | SNOMED     | Reinforced tracheostomy tube             | 465608000    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [4044008](https://athena.ohdsi.org/search-terms/terms/4044008)   | no          | SNOMED     | Tracheostomy tube                        | 129121000    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [605799](https://athena.ohdsi.org/search-terms/terms/605799)     | no          | SNOMED     | Tracheostomy tube cannula                | 1137710007   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [1076451](https://athena.ohdsi.org/search-terms/terms/1076451)   | no          | SNOMED     | Tracheostomy tube inner cannula          | 1343640004   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [37470851](https://athena.ohdsi.org/search-terms/terms/37470851) | no          | SNOMED     | Tracheostomy tube outer cannula          | 1363199005   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0               |
|          | [3661742](https://athena.ohdsi.org/search-terms/terms/3661742)   | no          | SNOMED     | Video intubation endotracheal tube       | 870581009    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0               |
|---       |---                                                               |---          |---         |---                                       |---           |---                                                                                                                  |
|          | [4148972](https://athena.ohdsi.org/search-terms/terms/4148972)   | no          | SNOMED     | Extubation of trachea                    | 309812005    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                      |
|          | [4231838](https://athena.ohdsi.org/search-terms/terms/4231838)   | no          | SNOMED     | Inadvertent tracheal extubation          | 405639008    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                      |
|          | [4150627](https://athena.ohdsi.org/search-terms/terms/4150627)   | no          | SNOMED     | Removal of endotracheal tube             | 271280005    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                      |
|          | [4012607](https://athena.ohdsi.org/search-terms/terms/4012607)   | no          | SNOMED     | Removal of tracheostomy tube             | 113153002    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                      |
|          | [4195943](https://athena.ohdsi.org/search-terms/terms/4195943)   | no          | SNOMED     | Ventilating tube removal by another phy… | 44482009     | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                      |
|---       |---                                                               |---          |---         |---                                       |---           |---                                                                                                                  |
|          | [4119642](https://athena.ohdsi.org/search-terms/terms/4119642)   | no          | SNOMED     | Awake intubation                         | 304341005    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4337045](https://athena.ohdsi.org/search-terms/terms/4337045)   | no          | SNOMED     | Blind nasal intubation                   | 232681006    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4140765](https://athena.ohdsi.org/search-terms/terms/4140765)   | no          | SNOMED     | Digital assisted intubation              | 427331009    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4082243](https://athena.ohdsi.org/search-terms/terms/4082243)   | no          | SNOMED     | Emergency laryngeal intubation           | 182682004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4335585](https://athena.ohdsi.org/search-terms/terms/4335585)   | no          | SNOMED     | Endobronchial intubation                 | 232687005    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4058031](https://athena.ohdsi.org/search-terms/terms/4058031)   | no          | SNOMED     | Endotracheal intubation, emergency proc… | 16883004     | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [37116698](https://athena.ohdsi.org/search-terms/terms/37116698) | no          | SNOMED     | Insertion of double lumen tracheobronch… | 733509002    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4013354](https://athena.ohdsi.org/search-terms/terms/4013354)   | no          | SNOMED     | Insertion of endotracheal tube           | 112798008    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4179373](https://athena.ohdsi.org/search-terms/terms/4179373)   | no          | SNOMED     | Insertion of endotracheal tube using la… | 429161001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4283807](https://athena.ohdsi.org/search-terms/terms/4283807)   | no          | SNOMED     | Intubation of larynx                     | 66861000     | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [40487536](https://athena.ohdsi.org/search-terms/terms/40487536) | no          | SNOMED     | Intubation of respiratory tract          | 447996002    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4056812](https://athena.ohdsi.org/search-terms/terms/4056812)   | no          | SNOMED     | Laryngeal intubation for inhalation      | 182709001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4335584](https://athena.ohdsi.org/search-terms/terms/4335584)   | no          | SNOMED     | Nasal intubation awake                   | 232680007    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4337617](https://athena.ohdsi.org/search-terms/terms/4337617)   | no          | SNOMED     | Nasotracheal fiberoptic intubation       | 232682004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4337616](https://athena.ohdsi.org/search-terms/terms/4337616)   | no          | SNOMED     | Nasotracheal intubation                  | 232679009    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4339623](https://athena.ohdsi.org/search-terms/terms/4339623)   | no          | SNOMED     | Oral intubation awake                    | 232675003    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4337615](https://athena.ohdsi.org/search-terms/terms/4337615)   | no          | SNOMED     | Orotracheal fiberoptic intubation        | 232678001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4335481](https://athena.ohdsi.org/search-terms/terms/4335481)   | no          | SNOMED     | Orotracheal intubation                   | 232674004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4287921](https://athena.ohdsi.org/search-terms/terms/4287921)   | no          | SNOMED     | Retrograde intubation                    | 397892004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4303945](https://athena.ohdsi.org/search-terms/terms/4303945)   | no          | SNOMED     | Tracheal intubation through a laryngeal… | 418613003    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|          | [4335583](https://athena.ohdsi.org/search-terms/terms/4335583)   | no          | SNOMED     | Tracheal intubation using rigid broncho… | 232677006    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0         |
|---       |---                                                               |---          |---         |---                                       |---           |---                                                                                                                  |
|          | [37158404](https://athena.ohdsi.org/search-terms/terms/37158404) | no          | SNOMED     | Invasive mechanical ventilation          | 1258985005   | [Invasive mechanical ventilation (306)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=306) v1.1.0 |
|---       |---                                                               |---          |---         |---                                       |---           |---                                                                                                                  |
|          | [4308797](https://athena.ohdsi.org/search-terms/terms/4308797)   | no          | SNOMED     | Trial of spontaneous breathing           | 424139009    | [Trial of spontaneous breathing (309)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=309) v1.0.0  |

## Guidance

A day is not defined as midnight-to-midnight but is a full 24-hour period
that starts at the beginning of mechanical ventilation.
The last period before end of ventilation is ignored if it
is less than 24 hours.


## Initial Population

```
All critically ill patients that are 18 years or older
    AND mechanical ventilated for at least 48 hours
    AND (are Intubated (Device Exposure: endotracheal or tracheostomy tube)
         OR a period
            between Intubation (Procedure) and Extubation (Procedure)
            overlaps the period in question)
during the observation period.
```

## Numerator

For each 24 hour period starting at 24 hours after the beginning of
mechanical ventilation there should be at least one period
with

```
"Trial of spontaneous breathing"
OR
(Extubation OR no mechanical ventilation for >= 5 [min])
```

## Numerator Exclusion

First 24 hours and incomplete last 24 hour period.


## Denominator

Number of 24 hour periods.


## Denominator Exclusion

First 24 hours and incomplete last 24 hour period.


## Expected

100 %


## Improvement Notation

A higher ratio indicates improvement.


## References

- Fichtner et al. 2025
  "S3-Leitlinie Invasive Beatmung und Einsatz extrakorporaler Verfahren bei akuter respiratorischer Insuffizienz"


## Comments
