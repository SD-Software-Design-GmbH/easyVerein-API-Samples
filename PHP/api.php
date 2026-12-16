<?php

/**
 * Functions shared by all samples.
 *
 * They add the API key, load all pages of a list, wait when the rate limit is
 * reached and turn every error response into an ApiError.
 *
 * Documentation: https://docs.easyverein.com/api/basics
 */

const HOST = 'https://easyverein.com/';
const BASE_URL = HOST . 'api/v3.0/';
const PAGE_SIZE = 100;
const MAX_ATTEMPTS = 5;

class ApiError extends RuntimeException
{
}

/** Sends a request. The path can also be a full easyVerein URL. */
function request(string $method, string $path, string|array|null $body = null): ?array
{
    $headers = ['Authorization: Bearer ' . getenv('EASYVEREIN_API_KEY')];
    // Text is sent as JSON, an array as a form with files
    if (is_string($body)) {
        $headers[] = 'Content-Type: application/json';
    }

    $curl = curl_init(str_starts_with($path, HOST) ? $path : BASE_URL . $path);
    curl_setopt_array($curl, [
        CURLOPT_CUSTOMREQUEST => $method,
        CURLOPT_HTTPHEADER => $headers,
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 60,
    ]);
    if ($body !== null) {
        curl_setopt($curl, CURLOPT_POSTFIELDS, $body);
    }

    for ($attempt = 1; ; $attempt++) {
        $content = curl_exec($curl);
        $status = curl_getinfo($curl, CURLINFO_RESPONSE_CODE);
        // 100 requests per minute are allowed, the API tells how many seconds to wait
        if ($status !== 429 || $attempt === MAX_ATTEMPTS) {
            break;
        }
        sleep(curl_getinfo($curl, CURLINFO_RETRY_AFTER) ?: 60);
    }

    if ($content === false) {
        throw new RuntimeException(curl_error($curl));
    }
    if ($status < 200 || $status >= 300) {
        throw new ApiError("$status: $content", $status);
    }
    return json_decode($content, true);
}

/** Loads all entries of a list. Without this, the API returns only the first page. */
function get_all(string $path, array $params = []): array
{
    $page = request('GET', $path . '?' . http_build_query(['limit' => PAGE_SIZE, ...$params]));
    $entries = $page['results'];
    while ($page['next']) {
        $page = request('GET', $page['next']);
        array_push($entries, ...$page['results']);
    }
    return $entries;
}

function post(string $path, array $data): array
{
    return request('POST', $path, json_encode($data, JSON_THROW_ON_ERROR));
}
