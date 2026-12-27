"""App version 1.2 (27 December 2026): Barn Dressage Plus can be bought once and kept; the yearly subscription is no
longer offered (it stays valid for anyone who has it, and versions before 1.2 still show it).
Applied after i18n_v111.py, in every language:
- faq:  (old, new) in the first FAQ answer
- term: (old, new) in the "Length and price" bullet of the terms
- once: a new terms bullet after the first one, about the one-time purchase"""
T = {
'tr': dict(faq=("aylık ya da yıllık Barn Dressage Plus aboneliğiyle açılır.", "Barn Dressage Plus ile açılır: bir kez öde ve kalıcı kullan ya da aylık abone ol."),
  term=("bir ay ya da bir yıl, otomatik yenilenir.", "bir ay, otomatik yenilenir (1.2'den önceki sürümlerde bir yıllık seçenek de vardır)."),
  once="Kalıcı Barn Dressage Plus: tek seferlik satın alma; yenilenmez, iptal gerekmez ve \"Satın alımları geri yükle\" ile geri gelir. Süren bir aboneliğin varsa onu ayrıca iptal etmen gerekir; kalıcı satın alma aboneliği durdurmaz."),
'en': dict(faq=("by the Barn Dressage Plus subscription (monthly or yearly).", "by Barn Dressage Plus: pay once and keep it, or subscribe monthly."),
  term=("one month or one year, auto-renewing.", "one month, auto-renewing (versions before 1.2 also offer one year)."),
  once="Barn Dressage Plus forever: a one-time purchase. It does not renew, there is nothing to cancel, and \"Restore purchases\" brings it back. If you have a running subscription, cancel it separately; the one-time purchase does not stop it."),
'de': dict(faq=("schaltet das Abo Barn Dressage Plus (monatlich oder jährlich) frei.", "schaltet Barn Dressage Plus frei: einmal bezahlen und behalten oder monatlich abonnieren."),
  term=("ein Monat oder ein Jahr, automatische Verlängerung.", "ein Monat, automatische Verlängerung (Versionen vor 1.2 bieten auch ein Jahr an)."),
  once="Barn Dressage Plus für immer: ein einmaliger Kauf. Er verlängert sich nicht, muss nicht gekündigt werden und kommt mit „Käufe wiederherstellen“ zurück. Ein laufendes Abo musst du separat kündigen; der einmalige Kauf beendet es nicht."),
'fr': dict(faq=("avec l’abonnement Barn Dressage Plus (mensuel ou annuel).", "avec Barn Dressage Plus : un seul paiement pour toujours ou un abonnement mensuel."),
  term=("un mois ou un an, renouvellement automatique.", "un mois, renouvellement automatique (les versions antérieures à la 1.2 proposent aussi un an)."),
  once="Barn Dressage Plus pour toujours : un achat unique. Il ne se renouvelle pas, il n’y a rien à annuler et « Restaurer les achats » le récupère. Si tu as un abonnement en cours, annule-le séparément ; l’achat unique ne l’arrête pas."),
'es': dict(faq=("con la suscripción Barn Dressage Plus (mensual o anual).", "con Barn Dressage Plus: un solo pago para siempre o una suscripción mensual."),
  term=("un mes o un año, con renovación automática.", "un mes, con renovación automática (las versiones anteriores a la 1.2 también ofrecen un año)."),
  once="Barn Dressage Plus para siempre: una compra única. No se renueva, no hay nada que cancelar y se recupera con «Restaurar compras». Si tienes una suscripción activa, cancélala por separado; la compra única no la detiene."),
'it': dict(faq=("con l’abbonamento Barn Dressage Plus (mensile o annuale).", "con Barn Dressage Plus: un solo pagamento per sempre o un abbonamento mensile."),
  term=("un mese o un anno, con rinnovo automatico.", "un mese, con rinnovo automatico (le versioni precedenti alla 1.2 offrono anche un anno)."),
  once="Barn Dressage Plus per sempre: un acquisto unico. Non si rinnova, non c’è nulla da disdire e si recupera con «Ripristina acquisti». Se hai un abbonamento attivo, disdicilo separatamente; l’acquisto unico non lo interrompe."),
'pt': dict(faq=("com a subscrição Barn Dressage Plus (mensal ou anual).", "com o Barn Dressage Plus: um só pagamento para sempre ou uma subscrição mensal."),
  term=("um mês ou um ano, renovação automática.", "um mês, renovação automática (as versões anteriores à 1.2 também oferecem um ano)."),
  once="Barn Dressage Plus para sempre: uma compra única. Não se renova, não há nada a cancelar e recupera-se com «Restaurar compras». Se tiveres uma subscrição ativa, cancela-a à parte; a compra única não a interrompe."),
'nl': dict(faq=("met het abonnement Barn Dressage Plus (per maand of per jaar).", "met Barn Dressage Plus: één keer betalen en houden, of een maandabonnement."),
  term=("één maand of één jaar, automatische verlenging.", "één maand, automatische verlenging (versies vóór 1.2 bieden ook één jaar aan)."),
  once="Barn Dressage Plus voor altijd: een eenmalige aankoop. Die wordt niet verlengd, je hoeft niets op te zeggen en „Aankopen herstellen” zet hem terug. Heb je een lopend abonnement, zeg dat dan apart op; de eenmalige aankoop stopt het niet."),
'bg': dict(faq=("с абонамента Barn Dressage Plus (месечен или годишен).", "с Barn Dressage Plus: еднократно плащане завинаги или месечен абонамент."),
  term=("един месец или една година, автоматично подновяване.", "един месец, автоматично подновяване (версиите преди 1.2 предлагат и една година)."),
  once="Barn Dressage Plus завинаги: еднократна покупка. Не се подновява, няма какво да се отменя и се връща с „Възстанови покупките“. Ако имате активен абонамент, отменете го отделно; еднократната покупка не го спира."),
'el': dict(faq=("με τη συνδρομή Barn Dressage Plus (μηνιαία ή ετήσια).", "με το Barn Dressage Plus: εφάπαξ πληρωμή για πάντα ή μηνιαία συνδρομή."),
  term=("ένας μήνας ή ένα έτος, αυτόματη ανανέωση.", "ένας μήνας, αυτόματη ανανέωση (οι εκδόσεις πριν από την 1.2 προσφέρουν και ένα έτος)."),
  once="Barn Dressage Plus για πάντα: εφάπαξ αγορά. Δεν ανανεώνεται, δεν χρειάζεται ακύρωση και επιστρέφει με την «Επαναφορά αγορών». Αν έχετε ενεργή συνδρομή, ακυρώστε την ξεχωριστά· η εφάπαξ αγορά δεν τη σταματά."),
'sr': dict(faq=("pretplatom Barn Dressage Plus (mesečnom ili godišnjom).", "uz Barn Dressage Plus: jedno plaćanje zauvek ili mesečna pretplata."),
  term=("mesec dana ili godinu dana, automatsko obnavljanje.", "mesec dana, automatsko obnavljanje (verzije pre 1.2 nude i godinu dana)."),
  once="Barn Dressage Plus zauvek: jednokratna kupovina. Ne obnavlja se, nema šta da se otkazuje i vraća se preko „Vrati kupovine“. Ako imate aktivnu pretplatu, otkažite je zasebno; jednokratna kupovina je ne zaustavlja."),
'hr': dict(faq=("pretplatom Barn Dressage Plus (mjesečnom ili godišnjom).", "uz Barn Dressage Plus: jedno plaćanje zauvijek ili mjesečna pretplata."),
  term=("mjesec dana ili godinu dana, automatsko obnavljanje.", "mjesec dana, automatsko obnavljanje (verzije prije 1.2 nude i godinu dana)."),
  once="Barn Dressage Plus zauvijek: jednokratna kupnja. Ne obnavlja se, nema se što otkazivati i vraća se preko „Vrati kupnje“. Ako imate aktivnu pretplatu, otkažite je zasebno; jednokratna kupnja je ne zaustavlja."),
'ro': dict(faq=("cu abonamentul Barn Dressage Plus (lunar sau anual).", "cu Barn Dressage Plus: o singură plată pentru totdeauna sau un abonament lunar."),
  term=("o lună sau un an, cu reînnoire automată.", "o lună, cu reînnoire automată (versiunile dinainte de 1.2 oferă și un an)."),
  once="Barn Dressage Plus pentru totdeauna: o achiziție unică. Nu se reînnoiește, nu ai nimic de anulat și revine cu „Restaurează achizițiile”. Dacă ai un abonament activ, anulează-l separat; achiziția unică nu îl oprește."),
}

def apply(target):
    assert set(T) == set(target), set(T) ^ set(target)
    for lang, x in T.items():
        t = target[lang]
        q, a = t['faq'][0]
        assert x['faq'][0] in a, (lang, 'faq')
        t['faq'][0] = (q, a.replace(*x['faq']))
        sub = t['terms']['sub']
        i = next(k for k, s in enumerate(sub) if x['term'][0] in s)
        sub[i] = sub[i].replace(*x['term'])
        sub.insert(1, x['once'])
