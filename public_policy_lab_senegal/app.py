"""Adaptateur Sénégal du Public Policy Lab (contrat `Country` d'openfisca-policy-app).

Le cœur commun aux pays TaxeIneq (`TaxeIneqCountry`, conventions de réplication, reclassements) reste dans
openfisca-ceq-afrique-ouest ; ce module ne porte que les choix propres au pays. Déplacé d'
`openfisca_ceq_afrique_ouest.app` le 16/12/2026 (un dépôt par pays), sans changement de contenu.
"""

from __future__ import annotations

from openfisca_ceq_afrique_ouest.app import (
    CUMULATED_BRACKETS,
    ClassificationOverride,
    ParameterConvention,
    ScaleTypeConvention,
    TaxeIneqCountry,
    _catalog,
)
from openfisca_policy_app.engine import ParameterSection


class Senegal(TaxeIneqCountry):
    code = "sn"
    legislation_country = "senegal"
    iso = "SEN"
    catalog = _catalog("Sénégal", "Senegal")
    parameter_sections = TaxeIneqCountry.parameter_sections + (
        ParameterSection("section.income_tax", (
            "prelevements_obligatoires.impots_directs.bareme_impot_progressif",
            "prelevements_obligatoires.impots_directs.abattement_proportionnel")),
    )
    # Décision du 13/12/2026 : rail légal à 18 %, rail TaxeIneq à 10 % (variante « taxeineq »).
    classification_overrides = (
        ClassificationOverride(
            code_coicop="11.1.1.1.1", label="Repas hors domicile", tax="tva",
            expected="taux_reduit", legal="taux_normal",
            source="Taux normal de 18 % : art. 299 du CGI de 1992 réécrit par la loi 2001-07 (puis art. "
                   "369 du CGI 2012). En 2011, le taux de 10 % ne vise que l'hébergement et la "
                   "restauration des établissements d'hébergement touristique agréés (texte instituant "
                   "le 10 % non retrouvé). Seule la feuille Prdts+taxe_SEN de Produits_SEN.xlsx dit 10 % ; "
                   "les feuilles plus anciennes du classeur disent 18 %.",
            effect="Environ 1,1 % de la consommation non durable ; la TVA sur ce poste passe de 10 % "
                   "à 18 % à dépenses TTC fixes. Non traité : la restauration informelle (non-assujettis "
                   "au forfait ou à la CGU) y est taxée comme la formelle."),
    )
    # Décision du 14/12/2026 : un seul openfisca-senegal (>= 0.18 depuis la publication du 14/12, droit
    # corrigé) ; le rail TaxeIneq remet la valeur de la branche ceq.
    replication_conventions = (
        ParameterConvention(
            parameter="prelevements_obligatoires.prelevements_sociaux.maladie.plafond_mensuel",
            start="2011-01-01", stop="2013-02-17", value=250000.0, legal_value=60000.0,
            source="Branche ceq d'openfisca-senegal (7c9b696) : 250 000 dès 2011. Droit (openfisca-senegal "
                   "0.17) : 60 000 jusqu'au 2013-02-18 (décret n° 75-895, lu dans le rapport de présentation "
                   "du décret n° 2012-832), puis 250 000 (arrêté interministériel n° 2159 du 18-02-2013).",
            effect="Cotisation maladie (2 % salarié, 2 % employeur) des salaires mensuels entre 60 000 et "
                   "250 000 FCFA, et par l'inversion, leur salaire brut reconstitué."),
    ) + tuple(
        # Décision du 14/12/2026 (option A) : openfisca-senegal 0.18 lit les barèmes forfaitaires de la CGU
        # d'avant 2013 en montant unique de la tranche atteinte (CGI, art. 77 ter) ; la branche ceq
        # additionnait les montants des tranches atteintes.
        ScaleTypeConvention(
            parameter=f"prelevements_obligatoires.impots_directs.cgu.montants.{scale}",
            value=CUMULATED_BRACKETS, legal_value="single_amount",
            source="Branche ceq d'openfisca-senegal (7c9b696) : barème sans type, lu par openfisca-core en "
                   "montants cumulés. Droit (openfisca-senegal 0.18, ancien CGI art. 77 ter) : montant "
                   "forfaitaire de la seule tranche atteinte.",
            effect="CGU (contribution_globale_unique, formule 2007-2012) des personnes de la catégorie CGU "
                   "au-delà de la 1re tranche, et par l'inversion leur revenu non salarial brut. Mesure du "
                   "14/12/2026 (2011, sans calage) : 310 personnes, CGU pondérée 34,6 Md FCFA cumulée contre "
                   "12,0 Md en tranche unique.")
        for scale in ("revendeurs_ciment_et_denrees_alimentaires", "autres_producteurs_et_revendeurs",
                      "prestataires_service")
    )


COUNTRY = Senegal()
