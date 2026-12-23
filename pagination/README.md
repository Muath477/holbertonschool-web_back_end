# Pagination

Paginating the `Popular_Baby_Names.csv` dataset: simple page and page_size parameters, hypermedia metadata, and
pagination that stays correct when rows are deleted between two requests.

## Files

| File | Description |
| --- | --- |
| `0-simple_helper_function.py` | `index_range(page, page_size)`: start and end indexes of a 1-indexed page. |
| `1-simple_pagination.py` | `Server.get_page(page, page_size)`: the rows of one page, or an empty list when out of range. |
| `2-hypermedia_pagination.py` | `Server.get_hyper(page, page_size)`: the page plus `next_page`, `prev_page` and `total_pages`. |
| `3-hypermedia_del_pagination.py` | `Server.get_hyper_index(index, page_size)`: a page that starts at an index and skips deleted rows. |

## Requirements

- Python 3.9, files start with `#!/usr/bin/env python3`
- Code style checked with `pycodestyle`
- Every module and function is documented and type-annotated
- `Popular_Baby_Names.csv` sits in the same folder when running the main files
