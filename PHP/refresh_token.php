<?php

/**
 * Renews the API key. Run this once a day.
 *
 * A key is valid for 30 days. From day 15 on, this returns a new key, before
 * that the current one. The old key stops working immediately, also in every
 * other program that uses it.
 *
 * Documentation: https://docs.easyverein.com/api/authentication
 */

// Keep this file outside of the folder that your web server delivers
const KEY_FILE = 'easyverein.key';

$oldKey = trim(file_get_contents(KEY_FILE));
$context = stream_context_create(['http' => ['header' => "Authorization: Bearer $oldKey"]]);
$response = file_get_contents('https://easyverein.com/api/v3.0/refresh-token', false, $context);
if ($response === false) {
    exit(1);
}

$newKey = json_decode($response, true, flags: JSON_THROW_ON_ERROR)['Bearer'];
// Save the new key right away, without it you lose access
file_put_contents(KEY_FILE, $newKey);
echo $newKey === $oldKey ? "The key is still up to date\n" : "The key was renewed\n";
