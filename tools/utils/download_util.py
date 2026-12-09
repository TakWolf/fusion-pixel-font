from pathlib import Path

import httpx
from tqdm import tqdm


def download_file(url: str, file_path: Path) -> None:
    with httpx.stream('GET', url, follow_redirects=True) as response:
        response.raise_for_status()

        tmp_file_path = file_path.with_suffix(f'{file_path.suffix}.download')
        with tmp_file_path.open('wb') as file:
            total = int(response.headers['Content-Length']) if 'Content-Length' in response.headers else 0
            with tqdm(total=total) as progress:
                for chunk in response.iter_bytes():
                    file.write(chunk)
                    progress.update(len(chunk))
        tmp_file_path.rename(file_path)
