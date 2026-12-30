<?php
/** Traitement du formulaire de devis : envoie la demande par e-mail, ne stocke rien. */
declare(strict_types=1);
const DESTINATAIRE = 'info@hygiene-hexagone.fr';
const EXPEDITEUR = 'info@hygiene-hexagone.fr'; // doit être une boîte du domaine (SPF/DKIM)
const LIMITE_PAR_HEURE = 8;

header('X-Robots-Tag: noindex');
header('Cache-Control: no-store');
$json = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function repondre(int $code, bool $ok, string $texte): never {
    global $json;
    http_response_code($code);
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'message' => $texte], JSON_UNESCAPED_UNICODE);
        exit;
    }
    header('Content-Type: text/html; charset=utf-8');
    $t = htmlspecialchars($texte, ENT_QUOTES, 'UTF-8');
    $titre = $ok ? 'Demande envoyée' : 'Demande non envoyée';
    echo "<!DOCTYPE html><html lang=\"fr\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><meta name=\"robots\" content=\"noindex\"><title>$titre</title><link rel=\"stylesheet\" href=\"/assets/site.css\"></head><body><main class=\"wrap prose legal\"><h1>$titre</h1><p>$t</p><p><a href=\"/contact\">Revenir au formulaire</a> ou <a href=\"/\">à l’accueil</a></p></main></body></html>";
    exit;
}
function champ(string $nom, int $max, bool $multi = false): string {
    $v = $_POST[$nom] ?? '';
    if (!is_string($v) || !mb_check_encoding($v, 'UTF-8')) return '';
    $v = preg_replace($multi ? '/[^\P{C}\n]/u' : '/\p{C}+/u', $multi ? '' : ' ', str_replace("\r\n", "\n", $v)) ?? '';
    return mb_substr(trim($v), 0, $max);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST'); repondre(405, false, 'Utilisez le formulaire de contact pour envoyer une demande.');
}
if (champ('site_web', 50) !== '') repondre(200, true, 'Merci, votre demande est envoyée.'); // robot

$tel = champ('telephone', 25);
$mail = filter_var(champ('email', 120), FILTER_VALIDATE_EMAIL);
if (!preg_match('/^[0-9+ .()\-]{8,25}$/', $tel) || strlen(preg_replace('/\D/', '', $tel)) < 8)
    repondre(422, false, 'Vérifiez le numéro de téléphone : il semble incomplet.');
if (!$mail) repondre(422, false, 'Vérifiez l’adresse mail : elle semble incomplète.');

// Limite simple par adresse IP (empreinte non réversible, fichier temporaire)
$f = sys_get_temp_dir() . '/hh_' . hash('sha256', ($_SERVER['REMOTE_ADDR'] ?? '') . date('YmdH') . __DIR__);
$n = (int) @file_get_contents($f);
if ($n >= LIMITE_PAR_HEURE) repondre(429, false, 'Trop de demandes envoyées. Appelez-nous au 07 80 96 36 92.');
@file_put_contents($f, (string) ($n + 1), LOCK_EX);

$sujet = champ('sujet', 60); $ville = champ('ville', 80);
$corps = "Nouvelle demande depuis hygiene-hexagone.fr\n\n"
    . 'Nom : ' . champ('nom', 80) . "\nPrénom : " . champ('prenom', 80) . "\nTéléphone : $tel\nE-mail : $mail\n"
    . "Problème : $sujet\nVille : $ville\n\nMessage :\n" . champ('message', 3000, true) . "\n";
$objet = '=?UTF-8?B?' . base64_encode(trim('Devis : ' . ($sujet ?: 'demande') . ($ville ? " ($ville)" : ''))) . '?=';
$entetes = ['From' => 'Site Hygiene Hexagone <' . EXPEDITEUR . '>', 'Reply-To' => $mail, 'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8', 'Content-Transfer-Encoding' => 'base64'];
if (!@mail(DESTINATAIRE, $objet, chunk_split(base64_encode($corps)), $entetes, '-f' . EXPEDITEUR))
    repondre(500, false, 'L’envoi a échoué. Appelez-nous au 07 80 96 36 92, nous prendrons votre demande par téléphone.');
repondre(200, true, 'Merci, votre demande est envoyée. Nous vous rappelons au numéro indiqué.');
