
import heapq
from collections import defaultdict

class Twitter:

    def __init__(self):
        # Dictionary stores tweets with timestamps.
        # Set stores the users each person follows.
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Increment timestamp and store the new tweet.
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # Include the user's own tweets and followed users' tweets.
        users = self.following[userId] | {userId}
        min_heap = []

        # Add the latest tweet from each user.
        for user in users:
            if self.tweets[user]:
                index = len(self.tweets[user]) - 1
                time, tweetId = self.tweets[user][index]

                # Negative timestamp makes the newest tweet come first.
                min_heap.append((-time, tweetId, user, index))

        heapq.heapify(min_heap)
        result = []

        # Get the 10 most recent tweets.
        while min_heap and len(result) < 10:
            time, tweetId, user, index = heapq.heappop(min_heap)
            result.append(tweetId)

            # Add the next older tweet from the same user.
            if index > 0:
                index -= 1
                next_time, next_tweet = self.tweets[user][index]

                heapq.heappush(
                    min_heap,
                    (-next_time, next_tweet, user, index)
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        # Set prevents duplicate follow relationships.
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # Remove the user from the following list.
        self.following[followerId].discard(followeeId)


# Time Complexity:
# postTweet(), follow(), unfollow(): O(1) average.
# getNewsFeed(): O(F + 10 log F), where F is the number of followed users.
#
# Space Complexity:
# O(T + R) for storing tweets and follow relationships.
# O(F) additional space for the heap.
