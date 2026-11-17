TruthHashtag= hashtags.drop(['first_seen','hashtag'], axis=1)
hashtags= hashtags.drop('truth_id', axis=1)
hashtags= hashtags.drop_duplicates(keep='first')