<?php

/**
 * Lists all active members with their email address.
 *
 * `query` selects the fields of the answer and can follow relations, here to
 * the contact. The API then loads only these fields and answers faster.
 *
 * Documentation: https://docs.easyverein.com/api/basics#feldauswahl
 */

require __DIR__ . '/api.php';

$members = get_all('member', [
    // Unknown filters are ignored without an error, so check the spelling
    'is_application' => 'false',
    'has_left' => 'false',
    'query' => '{id,membership_number,contact_details{name,primary_email}}',
]);

foreach ($members as $member) {
    $contact = $member['contact_details'];
    echo "{$member['membership_number']} {$contact['name']} {$contact['primary_email']}\n";
}
echo count($members), " active members\n";
