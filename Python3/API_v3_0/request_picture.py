"""Download the profile picture of a member.

File fields contain a URL. The download needs the same Authorization header as
every other request, otherwise you get the login page instead of the file.

Documentation: https://docs.easyverein.com/api/basics#datei-upload-und-download
"""

import api


def download_profile_picture(member_id, file_name):
    member = api.get(f"member/{member_id}", query="{profile_picture}")
    picture = api.request("GET", member["profile_picture"])
    with open(file_name, "wb") as file:
        file.write(picture.content)


if __name__ == "__main__":
    download_profile_picture(123, "picture.png")
    print("Saved picture.png")
