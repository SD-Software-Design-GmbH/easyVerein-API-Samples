"""Upload the profile picture of a member.

Files can only be added to an existing entry, with PATCH and as
multipart/form-data. The name of the form field is the name of the API field.

Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download
"""

import api


def upload_profile_picture(member_id, file_name):
    return api.upload(f"member/{member_id}", "profile_picture", file_name)


if __name__ == "__main__":
    member = upload_profile_picture(123, "picture.png")
    print(member["profile_picture"])
