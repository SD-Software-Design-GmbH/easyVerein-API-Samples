<?php

/**
 * Uploads the profile picture of a member.
 *
 * Files can only be added to an existing entry, with PATCH and as
 * multipart/form-data. The name of the form field is the name of the API field.
 *
 * Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download
 */

require __DIR__ . '/api.php';

function upload_profile_picture(int $memberId, string $fileName): array
{
    return request('PATCH', "member/$memberId", ['profile_picture' => new CURLFile($fileName)]);
}

$member = upload_profile_picture(123, 'picture.png');
echo $member['profile_picture'], "\n";
