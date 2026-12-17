# Indicator 08

## Title

Advance care plan


## ID

08


## Short Name

08-adv-care-plan


## Description

Critically ill patients on an intensive care unit or their relatives should be
consulted regarding care/treatment plans.


## Justification


## Measuring Score

Ratio.


## Measuring Type

Process.


## Stratification

None.


## Definitions


## Guidance


## Mapping

**Notes:**
* Identify intensive care episodes using the concept [Intensive Care (32037)](https://athena.ohdsi.org/search-terms/terms/32037).
  See [INDICATE Mapping recommendations](https://indicate-eu.github.io/data-dictionary/#/mapping-recommendations).
  In CDM, ICU stays should be represented as a [`VISIT_OCCURRENCE`](https://ohdsi.github.io/CommonDataModel/cdm54.html#visit_occurrence) with `visit_type_concept_id = 32037`.

<!-- inject:Advance care plan agreed|Consultation with patient|Surrogate decision maker documented -->
| Priority | Concept ID                                                       | Descendants | Vocabulary | Concept Name                           | Concept Code     | DD Concept Set                                                                                                         |
|---       |---                                                               |---          |---         |---                                     |---               |---                                                                                                                     |
|          | [36685263](https://athena.ohdsi.org/search-terms/terms/36685263) | no          | SNOMED     | Advance care plan agreed               | 1095851000000100 | [Advance care plan agreed (288)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=288) v1.1.0           |
|---       |---                                                               |---          |---         |---                                     |---               |---                                                                                                                     |
|          | [37164964](https://athena.ohdsi.org/search-terms/terms/37164964) | no          | SNOMED     | Consultation with patient              | 1237136005       | [Consultation with patient (289)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=289) v1.3.0          |
|          | [4247376](https://athena.ohdsi.org/search-terms/terms/4247376)   | no          | SNOMED     | Discussion about care plan with family | 406140001        | [Consultation with patient (289)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=289) v1.3.0          |
|          | [37168078](https://athena.ohdsi.org/search-terms/terms/37168078) | no          | SNOMED     | Face to face consultation with patient | 1269515004       | [Consultation with patient (289)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=289) v1.3.0          |
|          | [4089048](https://athena.ohdsi.org/search-terms/terms/4089048)   | no          | SNOMED     | New patient consultation               | 185387006        | [Consultation with patient (289)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=289) v1.3.0          |
|---       |---                                                               |---          |---         |---                                     |---               |---                                                                                                                     |
|          | [762209](https://athena.ohdsi.org/search-terms/terms/762209)     | no          | SNOMED     | Active healthcare surrogate            | 3021000175108    | [Surrogate decision maker document… (290)](https://indicate-eu.github.io/data-dictionary/#/concept-sets?id=290) v1.1.0 |

## Initial Population

All critically ill patients that are 18 years or older
    AND have been more than 72 hours on ICU
during the observation period.

## Numerator

At least once during the first 72 hours for each patient
there has to be

Advance care plan agreed
AND
(Consultation with patient OR Discussion about care plan with family)
AND
Surrogate decision maker documented


## Numerator Exclusion

None.


## Denominator

Initial population.

## Denominator Exclusion

None.


## Expected

100 %

## Improvement Notation

A higher ratio indicates improvement.


## References


## Comments
