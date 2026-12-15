/**
 * Uploads the profile picture of a member.
 *
 * Files can only be added to an existing entry, with PATCH and as
 * multipart/form-data. The name of the form field is the name of the API field.
 *
 * Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download
 */

import { readFile } from 'node:fs/promises'
import * as api from './api.mjs'

async function uploadProfilePicture(memberId, fileName) {
  const form = new FormData()
  form.append('profile_picture', new Blob([await readFile(fileName)]), fileName)
  // Without a Content-Type header: fetch sets it together with the form boundary
  return api.request('PATCH', `member/${memberId}`, { body: form })
}

const member = await uploadProfilePicture(123, 'picture.png')
console.log(member.profile_picture)
