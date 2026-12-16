<?php

/**
 * Creates a member.
 *
 * A member consists of two entries: the contact with name and address, and the
 * membership itself. The contact has to exist first.
 *
 * With 'is_application' => true in the second request, this creates a
 * membership application instead.
 *
 * Documentation: https://docs.easyverein.com/api/data-model#mitglied-anlegen
 */

require __DIR__ . '/api.php';

function create_member(string $firstName, string $familyName, string $email, string $joinDate): array
{
    $contact = post('contact-details', [
        'first_name' => $firstName,
        'family_name' => $familyName,
        'private_email' => $email,
    ]);
    try {
        return post('member', [
            'contact_details' => $contact['id'],
            // The login name of the member, it can be used only once
            'email_or_user_name' => $email,
            'join_date' => $joinDate,
        ]);
    } catch (ApiError $error) {
        // Otherwise a contact without a member would be left over
        request('DELETE', "contact-details/{$contact['id']}");
        throw $error;
    }
}

$member = create_member('Erika', 'Mustermann', 'erika@example.org', '2027-01-01');
echo "Created member {$member['id']}\n";
