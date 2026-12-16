/**
 * Renews the API key. Run this once a day.
 *
 * A key is valid for 30 days. From day 15 on, this returns a new key, before
 * that the current one. The old key stops working immediately, also in every
 * other program that uses it.
 *
 * Documentation: https://docs.easyverein.com/api/authentication
 */

import { readFile, writeFile } from 'node:fs/promises'

const KEY_FILE = 'easyverein.key'

const oldKey = (await readFile(KEY_FILE, 'utf8')).trim()
const response = await fetch('https://easyverein.com/api/v3.0/refresh-token', {
  headers: { Authorization: `Bearer ${oldKey}` }
})
if (!response.ok) throw new Error(`${response.status}: ${await response.text()}`)

const { Bearer: newKey } = await response.json()
// Save the new key right away, without it you lose access
await writeFile(KEY_FILE, newKey)
console.log(newKey === oldKey ? 'The key is still up to date' : 'The key was renewed')
