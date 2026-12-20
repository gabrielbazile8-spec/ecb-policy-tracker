# La BCE est-elle trop stricte ou trop accommodante ?

*[English version](README.md)*

Une petite étude reproductible. Elle compare le **taux de la facilité de dépôt de la BCE** à ce que recommanderait une **règle de Taylor**, puis calcule le **taux d'intérêt réel**, de 1999 à aujourd'hui. Toutes les données sont officielles et téléchargées directement depuis le [portail de données de la BCE](https://data.ecb.europa.eu).

![Taux de dépôt de la BCE et règle de Taylor](figures/fr/taylor_vs_ecb.png)

## La question
La règle de Taylor donne une référence simple pour le taux directeur, en fonction de l'inflation et de l'état de l'économie :

$$ i^{règle} = r^* + \pi + 0{,}5\,(\pi - \pi^*) + 0{,}5\,\text{écart de production} $$

- $\pi$ : l'inflation sur un an. Version de base : l'inflation **sous-jacente**, hors énergie et alimentation. Variante : l'inflation **totale**.
- $\pi^* = 2\,\%$ : la cible de la BCE.
- écart de production : l'écart entre le PIB réel et le PIB potentiel, en %.
- $r^*$ : le taux d'intérêt réel « neutre », qui ne freine ni ne stimule l'économie. On ne peut pas l'observer, donc je montre une **fourchette de 0 % à 1 %** plutôt qu'un chiffre unique.

Quand l'inflation monte d'un point, la règle relève le taux de 1,5 point. C'est le **principe de Taylor** : le taux nominal doit monter plus que l'inflation, sinon le taux *réel* baisse et la politique monétaire relance l'inflation au lieu de la freiner.

## Les résultats
| Période | Taux de dépôt moyen | Règle de Taylor moyenne (sous-jacente, r* = 0,5 %) | Écart moyen |
|---|---|---|---|
| 1999-2007 | 2,01 % | 1,89 % | +0,13 pt |
| 2008-2014 | 0,59 % | 1,27 % | −0,67 pt |
| 2015-2021 | −0,40 % | 0,98 % | −1,38 pt |
| 2022-2023 | 1,77 % | 6,69 % | **−4,92 pt** |
| 2024-aujourd'hui | 2,72 % | 3,32 % | −0,59 pt |

1. **Avant 2008, la BCE suivait à peu près la règle** : écart moyen de +0,1 point.
2. **Après 2008, sa politique est restée plus accommodante que la règle.** Elle a utilisé d'autres outils : taux négatifs et rachats massifs de titres (QE). Ces rachats ne se voient pas dans le taux directeur.
3. **2022 a été le plus grand retard** : en octobre 2022, le taux de dépôt était **environ 7 points sous la règle**. La BCE a commencé à monter ses taux en juillet 2022, bien après le début de la flambée de l'inflation.
4. **Le taux réel a été négatif 72 % des mois depuis 1999.** Il est redevenu positif en 2024, puis est retombé à environ −1,2 % en septembre 2026, quand l'inflation totale est remontée à 3,8 %.
5. **Dernier point complet (septembre 2026)** : avec une inflation sous-jacente de 2,5 % et une économie proche de son potentiel, la règle donne **entre 2,6 % et 3,6 %** selon r\* (3,1 % pour r\* = 0,5 %). Le taux de dépôt était alors de 2,50 %, en bas de cette fourchette. La BCE l'a depuis relevé à **2,75 %, à compter du 23 décembre 2026** ([taux directeurs de la BCE](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.fr.html)), ce qui le rapproche de la règle. Avec l'inflation totale, la règle monte à 5,1 %. Quelle inflation faut-il regarder ? C'est une vraie question pour le Conseil des gouverneurs.

![Taux réel](figures/fr/real_rate.png)

## Données (toutes officielles, BCE)
| Série | Code |
|---|---|
| Taux de la facilité de dépôt | `FM.D.U2.EUR.4F.KR.DFR.LEV` |
| Inflation IPCH totale, sur un an | `HICP.M.U2.N.000000.4D0.ANR` |
| Inflation IPCH hors énergie, alimentation, alcool et tabac | `HICP.M.U2.N.XEF000.4D0.ANR` |
| PIB réel de la zone euro | `MNA.Q.Y.I10.W2.S1.S1.B.B1GQ._Z._Z._Z.EUR.LR.N` |

## Méthode et limites
- **Écart de production** : estimé avec un filtre de Hodrick-Prescott, qui sépare la tendance du cycle. La méthode est simple et transparente, mais les dernières valeurs sont révisées quand de nouvelles données arrivent. Elle produit aussi le creux brutal de 2020 (la règle tombe à −6 %). C'est un effet du choc Covid, pas une vraie recommandation.
- **La règle ignore les autres outils de la BCE** : QE, prêts aux banques, communication sur les taux futurs. Une règle sous 0 % veut dire « il faut assouplir davantage », pas « il faut mettre les taux à −6 % ».
- **r\* est incertain**, d'où la fourchette.
- Le taux réel est calculé **ex post**, avec l'inflation passée. Une mesure ex ante utiliserait les anticipations d'inflation.

## Reproduire les résultats
```bash
uv sync
uv run pytest -q                    # tests (Fisher, principe de Taylor, filtre HP)
uv run python analysis.py --lang fr # graphiques en français dans figures/fr/
```

