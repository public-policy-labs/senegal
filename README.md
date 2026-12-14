# Public Policy Lab — Sénégal

Adaptateur pays (contrat `Country`), vues propres au Sénégal et configuration de l'instance `lab-senegal.tax-benefit.org` (identifiant `senegal`). L'adaptateur (`app.py`) est sorti d'`openfisca/openfisca-ceq-afrique-ouest` le 16/12/2026 ; afrique-ouest reste fournisseur de données et de scénarios ; législation : `openfisca-senegal`.

Partie de [Public Policy Lab](https://github.com/public-policy-labs) : moteur et interface génériques dans [openfisca-policy-app](https://github.com/public-policy-labs/openfisca-policy-app) ; organisation et plan de migration dans [docs/mutualisation-entre-pays.md](https://github.com/public-policy-labs/openfisca-policy-app/blob/main/docs/mutualisation-entre-pays.md) (section « Organisation et noms »).

État (16/12/2026) : adaptateur migré (paquet `public_policy_lab_senegal`, voir ci-dessous).

Instance : en ligne depuis le 16/12/2026 sur https://lab-senegal.tax-benefit.org (connexion Keycloak, rôle `lab-senegal-lecteur`), déployée par [public-policy-labs/deploy](https://github.com/public-policy-labs/deploy) (`pays/senegal`).

## Adaptateur pays

Le paquet `public_policy_lab_senegal` déclare le pays `senegal` auprès d'[openfisca-policy-app](https://github.com/public-policy-labs/openfisca-policy-app)
(groupe de points d'entrée `openfisca_policy_app.countries`). La classe `public_policy_lab_senegal.app:COUNTRY` hérite de
`TaxeIneqCountry` d'[openfisca-ceq-afrique-ouest](https://github.com/openfisca/openfisca-ceq-afrique-ouest), qui porte le cœur
commun (enquête harmonisée TaxeIneq 2011, rails `reference` et `taxeineq`, conventions de réplication). Ce dépôt ne
garde que les choix propres au pays. Déplacé d'afrique-ouest le 16/12/2026, sans changement de contenu.

```bash
pip install -e ".[dev]"
POLICY_APP_COUNTRY=senegal python -m openfisca_policy_app.shiny --port 8766
```

Données : l'enquête et la nomenclature ne sont pas publiques ; elles sont lues hors dépôt par
`raw_data.ini` d'openfisca-survey-manager (sections `[ceq]` et `[senegal]`). Sans elles, seuls les tests sans données
tournent (c'est le cas en CI). Limites et contrôles : voir `documentation/app-multipays.md` d'afrique-ouest.
