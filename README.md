# Truth Social Data Warehouse

Project for Laboratory of Data Science / Decision Support Systems, Module II (University of Pisa, academic year 2026/2027), Group 14.

The project analyses activity on [Truth Social](https://truthsocial.com/), Donald Trump's social network. Starting from raw data on posts, users and interactions, we built a data warehouse on SQL Server and used it to study which topics and accounts generate the most reactions. The work covers the whole pipeline: data cleaning, topic classification of the posts, loading, analysis with SSIS, an OLAP cube with MDX queries, and Power BI dashboards.

## Data

The original files are in `ProjectData/`: posts, users, followers, hashtags, media, external links, quotes and a sample of events. An event is a single action on a post: creation (`CR`), like (`LI`), repost (`RET`) or reply (`REP`). The full set of events, covering 2022-2024, is on the course server.

After cleaning, the data contains:

| Data | Rows |
|---|---:|
| Posts | 929,526 |
| Users | 487,297 |
| Events (sample only) | 291,842 |

## How it works

1. **Cleaning**: we removed duplicates, recovered missing authors, corrected dates and references between posts, and integrated the additional Trump posts.
2. **Categories**: BERTopic, trained on 50,000 posts, assigns each post to one of 30 categories (for example "Biden", "Sports", "FBI and Court Cases"). Two of them are residual: "Unassigned" and "Non-Text or Short Post".
3. **Data warehouse**: a star schema with events as facts and users, posts and dates as dimensions. There are two copies: the `_python` tables contain the sample, the `_IS` tables contain the full set of events.
4. **Analysis**: SSIS packages, an OLAP cube with MDX queries, and interactive dashboards, all based on the full set of events.

## Main results

- **Night and day**: 36% of posts are published between 8pm and 8am, but likes are split almost evenly between night and day.
- **Topics**: "Trump / MAGA" is the category with the most likes overall, but on average it receives 15% fewer likes per post than the other categories. The best performers are "Travelling" (1.44 times the average of the other categories), "Endorsements and rallies" (1.28) and "Food and cooking" (1.23).
- **Trump's posts**: posts about "2000 Mules" exceed his average number of likes by at least one standard deviation in 45% of cases, those about "Women in politics" in 28% and those about "FBI and Court Cases" in 25%.
- **Hashtags**: posts with `#2000Mules` collect 413 events on average, against 45 for posts without hashtags.
- **Biden's withdrawal (July 21, 2024)**: in the three categories considered (Biden, endorsements and rallies, women in politics), events grow by 33% compared with the previous week.
- **Trump in 2022**: the likes he receives go from about 179 thousand (April 28 - May) to 1.2 million (June - July) and 2.4 million (August - September, the period of the Mar-a-Lago raid).

| Reaction to Biden's withdrawal | Trump's activity in 2022 |
|---|---|
| [PDF dashboard](Assignment_20.pdf) | [PDF dashboard](Assignment_21.pdf) |

## Folder structure

| Assignment | Content | File |
|---|---|---|
| 1 | Data cleaning | [assignment_1.ipynb](assignment_1.ipynb) |
| 2 | Post categories | [assingment_2.ipynb](assingment_2.ipynb) |
| 3 | Table creation | [assignment_3.sql](assignment_3.sql) |
| 4 | Splitting the data into one CSV per table | [assignment_4.py](assignment_4.py) |
| 5 | Loading the `_python` tables | [assignment_5.py](assignment_5.py) |
| 6 | Downloading part of the events from the server | [assignment_6.py](assignment_6.py) |
| 7 | Loading the `_IS` tables with SSIS | [Assignment_7/](Assignment_7) |
| 8 | Night/day ratio per user | [Assignment_8/](Assignment_8) |
| 9 | Likes per post, by category and month | [Assignment_9/](Assignment_9) |
| 10 | Comparison of average likes between categories | [Assignment_10/](Assignment_10) |
| 11 | Trending and flopping posts per user and category | [assignment_11/](assignment_11) |
| 12 | Reply/like ratio of five accounts with many followers | [assignment_12/](assignment_12) |
| 13 | Reactions to posts by hashtag | [assignment_13/](assignment_13) |
| 14 | OLAP cube | [assignment_14/](assignment_14) |
| 15 | Monthly events per account | [assignment_15.mdx](assignment_15/assignment_15.mdx) |
| 16 | Media storage space per year | [Assignment_16.mdx](Assignment_16.mdx) |
| 17 | Yearly change in events per category | [Assignment_17.mdx](Assignment_17.mdx) |
| 18 | Categories with growing likes per season | [assignment_18.mdx](assignment_18/assignment_18.mdx) |
| 19 | Monthly like peaks and the authors behind them | [Assignment19.mdx](Assignment19.mdx) |
| 20 | Dashboard on Biden's withdrawal | [Assignment_20.pbix](Assignment_20.pbix) |
| 21 | Dashboard on Trump's activity | [Assignment_21.pbix](Assignment_21.pbix) |

`punto_1/` contains the data produced by assignments 1 and 2, `punto_4/` the CSV files produced by assignment 4. The results of assignments 8 to 13 are in the CSV files in their folders.

## How to run it

Requirements:

- Git LFS, because the data files are large (`git lfs pull` after cloning)
- Python 3 with `pandas`, `lxml`, `liac-arff`, `scikit-learn`, `torch`, `bertopic`, `umap-learn` and `pyodbc`
- ODBC Driver 18 for SQL Server and access to the course server
- Visual Studio with the SSIS and SSAS extensions, SQL Server Management Studio and Power BI Desktop

Run the scripts from the main folder, in assignment order. `assignment_5.py` and `assignment_6.py` need your own credentials in the connection string. In the SSIS packages, the server connection and the file paths also need to be updated.
