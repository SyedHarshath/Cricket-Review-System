CRICKET REVIEW SYSTEM

I'm building a Retrieval Augmented Generation powered Application based on Cricket Analytics especially Indian Premier League and Syed Mushtaq Ali helping Franchises, Teams, Management, Analysts, Fans better understand the other world of Real Cricket i.e. DATA. 

I have collected IPL Phase wise - Powerplay, Middle overs, Death overs and Condition wise - Deciders, Tight Phases, Flat Pitches and Slow Pitches and also Versus Analytics on both Batters and Bowlers 

My system will help find Cricketers' strengths and weaknesses and further game improvement.

A quick glance on how I appproached the project:

First, I collected the data necessary for my analysis referring to multiple websites and found multiple raw unclean data, some of them were in direct csv/json formats but didn't have the significant features that I needed for Analysis.

I tried Web scraping on a website and got some interesting and useful data for my analysis.

I then started to build the project from scratch writing each line of code myself and figuring out what should I do next.

The process was quite an interesting one as debugging a lot of errors and tracing back covered a whole lot of time.

Then I tried to structure the project by making directories and modules clean and neat.

After successful conversion of the raw extracted data into csv files, I then stored it in a PostgreSQL database comprising of multiple tables which can further be extended to pgvector, helping building a powerful RAG-powered application, with vector embeddings and Relational Queries.

After successful database storage ingestion, I then tried out a simple BM25 search on a sample data to get a grasp on how it is working behind the scenes.

In fact, After storing it into the PostgreSQL Database, my idea was to extend to Weaviate Vector Database as I have used it in Programming Assignments of RAG course and I tried implementing it but the problem there was, we can use only a single collection in a database in Free tier and for further usage, we need to upgrade to a pro plan. So I dropped the plan, I tried to switch to ChromaDB, and tested it by storing some sample data and performing CRUD operations on it. It was a successful attempt. As I already had a PostgreSQL Database, I searched for how to integrate it with ChromaDB and there I found something Interesting of using pgvector which provides the flexibility of using Vector Embeddings along with Relational Joins which I thought might be useful for my specific use case.