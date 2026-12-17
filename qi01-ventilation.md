# Indicator 01

## Title

Lung-protective ventilation in Acute Respiratory Distress Syndrome (ARDS)


## ID

01


## Short Name

01-lpv-ards


## Description

Lung-protective mechanical ventilation should reduce inflammation and lung
damage.
Therefore patients with ARDS should be ventilated with a tidal volume around
6 mL/kg ideal body weight (IBW).
The positive end expiratory pressure (PEEP) should be adjusted according to the
ARDSnet PEEP table
(mild ARDS: low PEEP table, moderate/severe ARDS: high PEEP table).
The plateau pressure should be lower or equal 30 cmH2O.
The inspiratory pressure difference (driving pressure, Pdelta) should be lower
or equal 14 cmH2O.


## Justification

- Invasive mechanical ventilation with extreme parameters
  is associated with increased mortality in patients with ARDS.

- Fichtner et al., recommendations 32-2025/33-2025: PEEP

- Fichtner et al., recommendation 40-2025: VT around 6 mL/kg IBW

- Fichtner et al., recommendation 42-2025: Pplat <= 30 cmH2O

- Fichtner et al., recommendation 44-2025: Pdelta <= 14 cmH2O

## Measuring Score

Ratio.


## Measuring Type

Process.


## Stratification

None.


## Definitions

### ARDS severity

- mild:     `200 mmHg < PaO2/FiO2 <= 300 mmHg and PEEP >= 5 cmH2O`
- moderate: `100 mmHg < PaO2/FiO2 <= 200 mmHg and PEEP >= 5 cmH2O`
- severe:              `PaO2/FiO2 <= 100 mmHg and PEEP >= 5 cmH2O`

If no PaO2 is given in the last 6 hours we assume a mild ARDS.


### ARDSnet PEEP tables

The PEEP values will sometimes differ from the values in the table, e.g. PEEP =
6 cmH2O for an FiO2 of 0.3.

We would assume the PEEP as adequate if it is at least the value listed in the
tables below for a given FiO2.
The tables are based on the ARDS-network PEEP tables and simplified to the
lowest PEEP for each FiO2.

For the FiO2 we look up the next lowest entry in the table, e.g. 0.3 for 0.39.


#### low PEEP table

FiO2 | 0.3 | 0.5 | 0.6 | 0.8 | 1.0 |
|----|-----|-----|-----|-----|-----|
PEEP |   5 |   8 |  10 |  14 |  18 |

#### high PEEP table

FiO2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.9 |
|----|-----|-----|-----|-----|-----|
PEEP |   5 |  14 |  16 |  20 |  22 |


### Ideal Body Weight

If the entry IBW is given we chose the most recent one.

If it is missing
we calculate the ideal body weight (IBW) based on the Devine formula:
- women: `IBW = 45.5 [kg] + 0.91 [kg] * (body height [cm] - 152.4)`
- men:   `IBW = 50 [kg] + 0.91 [kg] * (body height [cm] - 152.4)`
- if the gender is not available:
         `IBW = 47.75 [kg] + 0.91 [kg] * (body height [cm] - 152.4)`

The IBW is calculated once for each patient and used for all
calculations.
If multiple body height entries are given we chose the most recent one.

### Plateau pressure

Not all ventilation devices record the plateau pressure (Pplat) in all ventilation modes.
If no Pplat measurement is available within the time window given in the notes of the *Numerator*, the observation counts as not fulfilled: it stays in the denominator and adds 0 to the numerator.

### Pressure difference

```
Pdelta = Pplat - PEEP
```


## Mapping

**Notes**:
* If more than one concepts are available at a specific time points the one with the highest priority (lowest number) should be used.
* ARDS Changed from 45552897 (ICD10 Code J80 which is a non-standard OMOP code) to 4195694
* Gender is encoded in `person` table (Female 8532, Male 8507), see [INDICATE Mapping Recommendations](https://indicate-eu.github.io/data-dictionary/#/mapping-recommendations).
* Identify intensive care episodes using the Intensive Care concept (32037).
  See [INDICATE Mapping recommendations](https://indicate-eu.github.io/data-dictionary/#/mapping-recommendations).
  In CDM, ICU stays should be represented as a [`VISIT_OCCURRENCE`](https://ohdsi.github.io/CommonDataModel/cdm54.html#visit_occurrence)) with `visit_type_concept_id = 32037`.

<!-- inject:Acute respiratory distress syndrome (ARDS)|Oxygen partial pressure in arterial blood|Body height|Ideal body weight|Intubation tube|Fraction of inspired oxygen (FiO2)|Extubation|Endotracheal intubation|Invasive mechanical ventilation|Horowitz index (PaO2/FiO2)|PEEP Concept|Plateau pressure (Pplat)|Tidal volume (Vt) -->
| Priority | Concept ID                                                       | Descendants | Vocabulary | Concept Name                               | Concept Code | DD Concept Set                                                                                                         |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [4195694](https://athena.ohdsi.org/search-terms/terms/4195694)   | no          | SNOMED     | Acute respiratory distress syndrome        | 67782005     | [Acute respiratory distress syndrom… (26)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=26) v1.1.0  |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
| 1        | [3027801](https://athena.ohdsi.org/search-terms/terms/3027801)   | no          | LOINC      | Oxygen \[Partial pressure\] in Arterial b… | 2703-7       | [Oxygen partial pressure in arteri… (152)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=152) v1.2.0 |
| 2        | [3022803](https://athena.ohdsi.org/search-terms/terms/3022803)   | no          | LOINC      | Oxygen \[Partial pressure\] adjusted to p… | 19255-9      | [Oxygen partial pressure in arteri… (152)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=152) v1.2.0 |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [607590](https://athena.ohdsi.org/search-terms/terms/607590)     | no          | SNOMED     | Body height                                | 1153637007   | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3036277](https://athena.ohdsi.org/search-terms/terms/3036277)   | no          | LOINC      | Body height                                | 8302-2       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3014149](https://athena.ohdsi.org/search-terms/terms/3014149)   | no          | LOINC      | Body height --lying                        | 8306-3       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3013842](https://athena.ohdsi.org/search-terms/terms/3013842)   | no          | LOINC      | Body height --post partum                  | 8305-5       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3008989](https://athena.ohdsi.org/search-terms/terms/3008989)   | no          | LOINC      | Body height --preoperative                 | 8307-1       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3015514](https://athena.ohdsi.org/search-terms/terms/3015514)   | no          | LOINC      | Body height --standing                     | 8308-9       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [37020737](https://athena.ohdsi.org/search-terms/terms/37020737) | no          | LOINC      | Body height --used for drug calculation    | 91370-7      | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [4177340](https://athena.ohdsi.org/search-terms/terms/4177340)   | no          | SNOMED     | Body height measure                        | 50373000     | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [3023540](https://athena.ohdsi.org/search-terms/terms/3023540)   | no          | LOINC      | Body height Measured                       | 3137-7       | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [600652](https://athena.ohdsi.org/search-terms/terms/600652)     | no          | SNOMED     | Recumbent body height                      | 1149101003   | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|          | [4093975](https://athena.ohdsi.org/search-terms/terms/4093975)   | no          | SNOMED     | Standing height                            | 248333004    | [Body height (274)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=274) v1.2.0                        |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [4062985](https://athena.ohdsi.org/search-terms/terms/4062985)   | no          | SNOMED     | Ideal body weight                          | 170804003    | [Ideal body weight (284)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=284) v1.2.0                  |
|          | [3032445](https://athena.ohdsi.org/search-terms/terms/3032445)   | no          | LOINC      | Ideal body weight                          | 50064-5      | [Ideal body weight (284)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=284) v1.2.0                  |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [45758564](https://athena.ohdsi.org/search-terms/terms/45758564) | no          | SNOMED     | Antimicrobial endotracheal tube            | 463327000    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4149922](https://athena.ohdsi.org/search-terms/terms/4149922)   | no          | SNOMED     | Armored endotracheal tube                  | 309801005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [45761574](https://athena.ohdsi.org/search-terms/terms/45761574) | no          | SNOMED     | Cuff-suction endotracheal tube             | 467766005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [45767499](https://athena.ohdsi.org/search-terms/terms/45767499) | no          | SNOMED     | Electromyographic endotracheal tube        | 704923004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4097216](https://athena.ohdsi.org/search-terms/terms/4097216)   | no          | SNOMED     | Endotracheal tube                          | 26412008     | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4327418](https://athena.ohdsi.org/search-terms/terms/4327418)   | no          | SNOMED     | Endotracheal tube with bronchial blocker   | 430553000    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [40486643](https://athena.ohdsi.org/search-terms/terms/40486643) | no          | SNOMED     | Endotracheal tube with directional tip     | 449298004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [1076472](https://athena.ohdsi.org/search-terms/terms/1076472)   | no          | SNOMED     | Fenestrated tracheostomy tube              | 1343696006   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [45773232](https://athena.ohdsi.org/search-terms/terms/45773232) | no          | SNOMED     | High-frequency ventilation endotracheal…   | 700604003    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [45772047](https://athena.ohdsi.org/search-terms/terms/45772047) | no          | SNOMED     | Laryngectomy tube                          | 470610002    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [36713922](https://athena.ohdsi.org/search-terms/terms/36713922) | no          | SNOMED     | Laryngectomy tube, non-sterile             | 718933007    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [45763195](https://athena.ohdsi.org/search-terms/terms/45763195) | no          | SNOMED     | Laser-resistant endotracheal tube          | 470227004    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4224877](https://athena.ohdsi.org/search-terms/terms/4224877)   | no          | SNOMED     | Magill type endotracheal tube              | 420673005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4223308](https://athena.ohdsi.org/search-terms/terms/4223308)   | no          | SNOMED     | Magill type nasal endotracheal tube        | 420855005    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4222389](https://athena.ohdsi.org/search-terms/terms/4222389)   | no          | SNOMED     | Magill type oral endotracheal tube         | 420344001    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4148970](https://athena.ohdsi.org/search-terms/terms/4148970)   | no          | SNOMED     | Nasal RAE endotracheal tube                | 309805001    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [1076494](https://athena.ohdsi.org/search-terms/terms/1076494)   | no          | SNOMED     | Non-fenestrated tracheostomy tube          | 1344664005   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [45758602](https://athena.ohdsi.org/search-terms/terms/45758602) | no          | SNOMED     | Operative tracheostomy tube                | 463384005    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [4148969](https://athena.ohdsi.org/search-terms/terms/4148969)   | no          | SNOMED     | Oral RAE endotracheal tube                 | 309804002    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4148025](https://athena.ohdsi.org/search-terms/terms/4148025)   | no          | SNOMED     | Oxford endotracheal tube                   | 309803008    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [37162306](https://athena.ohdsi.org/search-terms/terms/37162306) | no          | SNOMED     | Oxygen insufflation endotracheal tube      | 1187321001   | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4225181](https://athena.ohdsi.org/search-terms/terms/4225181)   | no          | SNOMED     | Preformed endotracheal tube                | 420977008    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [4149923](https://athena.ohdsi.org/search-terms/terms/4149923)   | no          | SNOMED     | RAE endotracheal tube                      | 309802003    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|          | [45760063](https://athena.ohdsi.org/search-terms/terms/45760063) | no          | SNOMED     | Reinforced tracheostomy tube               | 465608000    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [4044008](https://athena.ohdsi.org/search-terms/terms/4044008)   | no          | SNOMED     | Tracheostomy tube                          | 129121000    | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [605799](https://athena.ohdsi.org/search-terms/terms/605799)     | no          | SNOMED     | Tracheostomy tube cannula                  | 1137710007   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [1076451](https://athena.ohdsi.org/search-terms/terms/1076451)   | no          | SNOMED     | Tracheostomy tube inner cannula            | 1343640004   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [37470851](https://athena.ohdsi.org/search-terms/terms/37470851) | no          | SNOMED     | Tracheostomy tube outer cannula            | 1363199005   | [Tracheostomy tube (300)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=300) v1.3.0                  |
|          | [3661742](https://athena.ohdsi.org/search-terms/terms/3661742)   | no          | SNOMED     | Video intubation endotracheal tube         | 870581009    | [Endotracheal tube (299)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=299) v1.1.0                  |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [3020716](https://athena.ohdsi.org/search-terms/terms/3020716)   | no          | LOINC      | Inhaled oxygen concentration               | 3150-0       | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|          | [4353936](https://athena.ohdsi.org/search-terms/terms/4353936)   | no          | SNOMED     | Inspired oxygen concentration              | 250774007    | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|          | [42869590](https://athena.ohdsi.org/search-terms/terms/42869590) | no          | LOINC      | Oxygen/Gas total \[Pure volume fraction\]… | 71835-3      | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|          | [3026238](https://athena.ohdsi.org/search-terms/terms/3026238)   | no          | LOINC      | Oxygen/Inspired gas Respiratory system …   | 19996-8      | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|          | [3025408](https://athena.ohdsi.org/search-terms/terms/3025408)   | no          | LOINC      | Oxygen/Inspired gas Respiratory system …   | 19995-0      | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|          | [3024882](https://athena.ohdsi.org/search-terms/terms/3024882)   | no          | LOINC      | Oxygen/Total gas setting \[Volume Fracti…  | 19994-3      | [Fraction of inspired oxygen (FiO2) (301)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=301) v1.1.1 |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [4148972](https://athena.ohdsi.org/search-terms/terms/4148972)   | no          | SNOMED     | Extubation of trachea                      | 309812005    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                         |
|          | [4231838](https://athena.ohdsi.org/search-terms/terms/4231838)   | no          | SNOMED     | Inadvertent tracheal extubation            | 405639008    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                         |
|          | [4150627](https://athena.ohdsi.org/search-terms/terms/4150627)   | no          | SNOMED     | Removal of endotracheal tube               | 271280005    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                         |
|          | [4012607](https://athena.ohdsi.org/search-terms/terms/4012607)   | no          | SNOMED     | Removal of tracheostomy tube               | 113153002    | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                         |
|          | [4195943](https://athena.ohdsi.org/search-terms/terms/4195943)   | no          | SNOMED     | Ventilating tube removal by another phy…   | 44482009     | [Extubation (303)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=303) v1.1.0                         |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [4119642](https://athena.ohdsi.org/search-terms/terms/4119642)   | no          | SNOMED     | Awake intubation                           | 304341005    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4337045](https://athena.ohdsi.org/search-terms/terms/4337045)   | no          | SNOMED     | Blind nasal intubation                     | 232681006    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4140765](https://athena.ohdsi.org/search-terms/terms/4140765)   | no          | SNOMED     | Digital assisted intubation                | 427331009    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4082243](https://athena.ohdsi.org/search-terms/terms/4082243)   | no          | SNOMED     | Emergency laryngeal intubation             | 182682004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4335585](https://athena.ohdsi.org/search-terms/terms/4335585)   | no          | SNOMED     | Endobronchial intubation                   | 232687005    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4058031](https://athena.ohdsi.org/search-terms/terms/4058031)   | no          | SNOMED     | Endotracheal intubation, emergency proc…   | 16883004     | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [37116698](https://athena.ohdsi.org/search-terms/terms/37116698) | no          | SNOMED     | Insertion of double lumen tracheobronch…   | 733509002    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4013354](https://athena.ohdsi.org/search-terms/terms/4013354)   | no          | SNOMED     | Insertion of endotracheal tube             | 112798008    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4179373](https://athena.ohdsi.org/search-terms/terms/4179373)   | no          | SNOMED     | Insertion of endotracheal tube using la…   | 429161001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4283807](https://athena.ohdsi.org/search-terms/terms/4283807)   | no          | SNOMED     | Intubation of larynx                       | 66861000     | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [40487536](https://athena.ohdsi.org/search-terms/terms/40487536) | no          | SNOMED     | Intubation of respiratory tract            | 447996002    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4056812](https://athena.ohdsi.org/search-terms/terms/4056812)   | no          | SNOMED     | Laryngeal intubation for inhalation        | 182709001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4335584](https://athena.ohdsi.org/search-terms/terms/4335584)   | no          | SNOMED     | Nasal intubation awake                     | 232680007    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4337617](https://athena.ohdsi.org/search-terms/terms/4337617)   | no          | SNOMED     | Nasotracheal fiberoptic intubation         | 232682004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4337616](https://athena.ohdsi.org/search-terms/terms/4337616)   | no          | SNOMED     | Nasotracheal intubation                    | 232679009    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4339623](https://athena.ohdsi.org/search-terms/terms/4339623)   | no          | SNOMED     | Oral intubation awake                      | 232675003    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4337615](https://athena.ohdsi.org/search-terms/terms/4337615)   | no          | SNOMED     | Orotracheal fiberoptic intubation          | 232678001    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4335481](https://athena.ohdsi.org/search-terms/terms/4335481)   | no          | SNOMED     | Orotracheal intubation                     | 232674004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4287921](https://athena.ohdsi.org/search-terms/terms/4287921)   | no          | SNOMED     | Retrograde intubation                      | 397892004    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4303945](https://athena.ohdsi.org/search-terms/terms/4303945)   | no          | SNOMED     | Tracheal intubation through a laryngeal…   | 418613003    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|          | [4335583](https://athena.ohdsi.org/search-terms/terms/4335583)   | no          | SNOMED     | Tracheal intubation using rigid broncho…   | 232677006    | [Endotracheal intubation (305)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=305) v1.2.0            |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [37158404](https://athena.ohdsi.org/search-terms/terms/37158404) | no          | SNOMED     | Invasive mechanical ventilation            | 1258985005   | [Invasive mechanical ventilation (306)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=306) v1.1.0    |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [3029268](https://athena.ohdsi.org/search-terms/terms/3029268)   | no          | LOINC      | Horowitz index adjusted to patients act…   | 50989-3      | [Horowitz index (PaO2/FiO2) (313)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=313) v1.0.1         |
|          | [3029943](https://athena.ohdsi.org/search-terms/terms/3029943)   | no          | LOINC      | Horowitz index in Arterial blood           | 50984-4      | [Horowitz index (PaO2/FiO2) (313)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=313) v1.0.1         |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
| 1        | [42527140](https://athena.ohdsi.org/search-terms/terms/42527140) | no          | LOINC      | Total PEEP Respiratory system              | 76247-6      | [Total Positive End-Expiratory Pre… (385)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=385) v1.0.0 |
| 2        | [42528515](https://athena.ohdsi.org/search-terms/terms/42528515) | no          | LOINC      | Extrinsic PEEP Respiratory system          | 83386-3      | [Applied Positive End-Expiratory P… (318)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=318) v1.4.0 |
| 3        | [3016226](https://athena.ohdsi.org/search-terms/terms/3016226)   | no          | LOINC      | PEEP Respiratory system                    | 20075-8      | [Applied Positive End-Expiratory P… (318)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=318) v1.4.0 |
| 4        | [21490855](https://athena.ohdsi.org/search-terms/terms/21490855) | no          | LOINC      | PEEP Respiratory system --on ventilator    | 76248-4      | [Applied Positive End-Expiratory P… (318)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=318) v1.4.0 |
| 5        | [3022875](https://athena.ohdsi.org/search-terms/terms/3022875)   | no          | LOINC      | Positive end expiratory pressure settin…   | 20077-4      | [Applied Positive End-Expiratory P… (318)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=318) v1.4.0 |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
|          | [44782825](https://athena.ohdsi.org/search-terms/terms/44782825) | no          | SNOMED     | Airway plateau pressure                    | 698822002    | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|          | [3006369](https://athena.ohdsi.org/search-terms/terms/3006369)   | no          | LOINC      | Airway pressure --at zero inspiratory f…   | 20060-0      | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|          | [3012810](https://athena.ohdsi.org/search-terms/terms/3012810)   | no          | LOINC      | Airway pressure by Airway pressure moni…   | 20059-2      | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|          | [21490565](https://athena.ohdsi.org/search-terms/terms/21490565) | no          | LOINC      | Dynamic plateau pressure                   | 60802-6      | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|          | [36304439](https://athena.ohdsi.org/search-terms/terms/36304439) | no          | LOINC      | Pressure.plateau Respiratory system air…   | 60829-9      | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|          | [36303946](https://athena.ohdsi.org/search-terms/terms/36303946) | no          | LOINC      | Pressure.plateau Respiratory system air…   | 76259-1      | [Plateau pressure (Pplat) (320)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=320) v1.2.1           |
|---       |---                                                               |---          |---         |---                                         |---           |---                                                                                                                     |
| 1        | [44782826](https://athena.ohdsi.org/search-terms/terms/44782826) | no          | SNOMED     | Inspiratory tidal volume                   | 698823007    | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
| 2        | [4108448](https://athena.ohdsi.org/search-terms/terms/4108448)   | no          | SNOMED     | Spontaneous tidal volume                   | 250816009    | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
| 3        | [3012410](https://athena.ohdsi.org/search-terms/terms/3012410)   | no          | LOINC      | Tidal volume setting Ventilator            | 20112-9      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
| 4        | [4029625](https://athena.ohdsi.org/search-terms/terms/4029625)   | no          | SNOMED     | Tidal volume                               | 13621006     | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [44782827](https://athena.ohdsi.org/search-terms/terms/44782827) | no          | SNOMED     | Expiratory tidal volume                    | 698824001    | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [4353946](https://athena.ohdsi.org/search-terms/terms/4353946)   | no          | SNOMED     | Mandatory tidal volume                     | 250817000    | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [21490752](https://athena.ohdsi.org/search-terms/terms/21490752) | no          | LOINC      | Tidal volume expired Respiratory system…   | 75958-9      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [21490789](https://athena.ohdsi.org/search-terms/terms/21490789) | no          | LOINC      | Tidal volume expired Respiratory system…   | 76007-4      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3011767](https://athena.ohdsi.org/search-terms/terms/3011767)   | no          | LOINC      | Tidal volume expired spontaneous correc…   | 20106-1      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3020572](https://athena.ohdsi.org/search-terms/terms/3020572)   | no          | LOINC      | Tidal volume expired spontaneous uncorr…   | 20105-3      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3009097](https://athena.ohdsi.org/search-terms/terms/3009097)   | no          | LOINC      | Tidal volume expired spontaneous+mechan…   | 20108-7      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3015016](https://athena.ohdsi.org/search-terms/terms/3015016)   | no          | LOINC      | Tidal volume expired spontaneous+mechan…   | 20107-9      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3033780](https://athena.ohdsi.org/search-terms/terms/3033780)   | no          | LOINC      | Tidal volume inspired spontaneous+mecha…   | 20110-3      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3021470](https://athena.ohdsi.org/search-terms/terms/3021470)   | no          | LOINC      | Tidal volume inspired spontaneous+mecha…   | 20111-1      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3016166](https://athena.ohdsi.org/search-terms/terms/3016166)   | no          | LOINC      | Tidal volume inspired spontaneous+mecha…   | 20109-5      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3008805](https://athena.ohdsi.org/search-terms/terms/3008805)   | no          | LOINC      | Tidal volume sigh spontaneous+mechanica…   | 20114-5      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [21490854](https://athena.ohdsi.org/search-terms/terms/21490854) | no          | LOINC      | Tidal volume Ventilator --on ventilator    | 76222-9      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [36303816](https://athena.ohdsi.org/search-terms/terms/36303816) | no          | LOINC      | Tidal volume.inspired                      | 76221-1      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3017594](https://athena.ohdsi.org/search-terms/terms/3017594)   | no          | LOINC      | Tidal volume.spontaneous --on ventilator   | 20116-0      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3004732](https://athena.ohdsi.org/search-terms/terms/3004732)   | no          | LOINC      | Tidal volume.spontaneous+mechanical --o…   | 20118-6      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3007828](https://athena.ohdsi.org/search-terms/terms/3007828)   | no          | LOINC      | Tidal volume.spontaneous+mechanical cor…   | 20119-4      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |
|          | [3017707](https://athena.ohdsi.org/search-terms/terms/3017707)   | no          | LOINC      | Tidal volume.spontaneous+mechanical unc…   | 20121-0      | [Tidal volume (Vt) (322)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=322) v1.1.1                  |

## Guidance

We assume that the ventilator settings and measurements are reported at least
hourly.

If the PaO2/FiO2 ratio is not available it has to be calculated as follows:

The PaO2 is measured irregularly in an arterial blood gas analysis.
We assume that ventilated patients have a blood gas analysis every 4-6 hours.
The last PaO2 has to be taken for the calculation of PaO2/FiO2 ratio
(last observation carried forward, LOCF).
If it is missing or older than 6 hours we assume a mild ARDS.

The recommended PEEP has to be chosen as follows:
```
PEEPtable:
    IF PaO2/FiO2 is not given AND PaO2 was taken less than 6 hours before
current timepoint
        PaO2/FiO2 = LOCF(PaO2)/FiO2
    ELSE IF PaO2/FiO2 is not given AND PaO2 is missing or older than 6 hours
        PaO2/FiO2 = 300 mmHg

    IF PaO2/FiO2 > 200 mmHg
        low PEEP table
    ELSE
        high PEEP table

recommended PEEP:
    lowest PEEP in PEEPtable listed for the highest FiO2 <= measured FiO2
```

## Initial Population

```
All critically ill patients that are 18 years or older
    AND are mechanically ventilated
    AND (are Intubated (Device Exposure: endotracheal or tracheostomy tube)
         OR a period
            between Intubation (Procedure) and Extubation (Procedure)
            overlaps the period in question)
    AND (an ARDS is diagnosed
         OR PaO2/FiO2 < 200 mmHg)
during the observation period.
```

Notes:
* Intubation procedures that are recorded without an end time should be treated as occurring at a point in time given by the start time (the start time is mandatory according to OMOP CDM documentation). Accordingly, intubation procedures that are recorded with identical start and end times are acceptable.
* If there is no subsequent extubation procedure for a given intubation procedure, the intubated period should end at the start of the next intubation procedure, if any.
* An intubation procedure not followed by either an extubation procedure or another intubation procedure results in an unbounded intubated period so that the "intubated" criterion of the initial population is fulfilled from that point in time onward.
* When the initial population criterion is evaluated for a time `t`,
  * Any ARDS diagnoses are subject to the following constraints
    Let `t_as` be the recorded start time of an ARDS diagnosis which is considered for the criterion
    * If the diagnosis is recorded without an end time `t_ae` or the end time is the same as `t_as`, `t_ae` is assumed to be the end of the visit (observation period)
    * `t_as ≤ t ≤ t_ae` has to hold
    * At some point in time between `t_as` and `t_ae`, the patient has to be ventilated and intubated as defined above
  * The calculation of the PaO2/FiO2 fraction from PaO2 and FiO2 measurements is subject to several constraints.
    Let `t_p` be the time of the PaO2 measurement used in the calculation and let `t_f` be the time of the FiO2 measurement used in the calculation, the following conditions must hold
    * At time `t_p`, the patient has to be ventilated and intubated as defined above
    * For the selected PaO2 measurement `t_p ≤ t` and `t - t_p` is minimal among all PaO2 measurements
    * For the selected FiO2 measurement `t_f ≤ t` and `t - t_f` is minimal among all FiO2 measurements which also fulfill the next condition
    * `(t_p - 60 min) ≤ t_f ≤ t_p`

## Numerator

Each observation where ALL indicators are fulfilled is treated as
1 otherwise as 0.

```
COUNT
IF ALL(
    PEEP >= recommended PEEP
    AND
    4 * IBW <= VT <= 8 * IBW
    AND
    Pplat <= 30 cmH2O
    AND
    Pdelta <= 14 cmH2O
)
```

Notes:
* Let `t` be the time of the PEEP measurement
  * Let `t_p` be the time of Pplat measurement used in the calculation
    * The following conditions must hold: `(t - 2 hours) ≤ t_p ≤ t` and `t - t_p` is minimal among all such Pplat measurements
    * If no such Pplat measurement exists, the whole observation (`IF ALL(…)`) contributes `0` to the `COUNT`
  * Let `t_t` be the time of the tidal volume measurement used in the calculation
    * The following conditions must hold: `(t - 2 hours) ≤ t_t ≤ t` and `t - t_t` is minimal among all such tidal volume measurements
    * If no such tidal volume measurement exists, the whole observation (`IF ALL(…)`) contributes `0` to the `COUNT`

## Numerator Exclusion

None.


## Denominator

Number of observations.


## Denominator Exclusion

None.


## Expected

100 %


## Improvement Notation

A higher ratio indicates improvement.


## References

- Fichtner et al. 2025
  "S3-Leitlinie Invasive Beatmung und Einsatz extrakorporaler Verfahren bei akuter respiratorischer Insuffizienz"


## Comments
