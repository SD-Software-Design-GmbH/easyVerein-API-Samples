/**
 * Functions shared by all samples.
 *
 * They add the API key, load all pages of a list, wait when the rate limit is
 * reached and turn every error response into an ApiError.
 *
 * Use this only on a server. In a web page, every visitor could read the key.
 *
 * Documentation: https://docs.easyverein.com/api/basics
 */

import { setTimeout as sleep } from 'node:timers/promises'

const HOST = 'https://easyverein.com/'
const BASE_URL = `${HOST}api/v3.0/`
const PAGE_SIZE = 100
const MAX_ATTEMPTS = 5

export class ApiError extends Error {
  constructor(status, message) {
    super(`${status}: ${message}`)
    this.status = status
  }
}

/** Sends a request. The path can also be a full easyVerein URL. */
export async function request(method, path, { body, headers } = {}) {
  const url = path.startsWith(HOST) ? path : BASE_URL + path

  for (let attempt = 1; ; attempt++) {
    const response = await fetch(url, {
      method,
      body,
      headers: { Authorization: `Bearer ${process.env.EASYVEREIN_API_KEY}`, ...headers }
    })

    // 100 requests per minute are allowed, the API tells how many seconds to wait
    if (response.status === 429 && attempt < MAX_ATTEMPTS) {
      await sleep((response.headers.get('Retry-After') ?? 60) * 1000)
      continue
    }

    const text = await response.text()
    if (!response.ok) throw new ApiError(response.status, text)
    return text ? JSON.parse(text) : null
  }
}

export function get(path, params = {}) {
  return request('GET', `${path}?${new URLSearchParams(params)}`)
}

/** Loads all entries of a list. Without this, the API returns only the first page. */
export async function getAll(path, params = {}) {
  let page = await get(path, { limit: PAGE_SIZE, ...params })
  const entries = page.results
  while (page.next) {
    page = await request('GET', page.next)
    entries.push(...page.results)
  }
  return entries
}

export function post(path, data) {
  return request('POST', path, {
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  })
}

export function remove(path) {
  return request('DELETE', path)
}
