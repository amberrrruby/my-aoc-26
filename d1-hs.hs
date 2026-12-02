import Data.HashMap.Strict (fromListWith, toList)
import Data.List (sortOn)
import Data.Ord (Down(..))

main :: IO ()
main = do
    contents <- readFile "./d1-input.txt"
    let numbers = map (read :: String -> Int) $ lines contents
    let freq = toList $ fromListWith (+) [(num, 1) | num <- numbers]

    let revSortedFreq = sortOn (Down . snd) freq
    let sortedFreq = sortOn snd freq

    let resultTopThreeMostFreq = foldr ((*) . fst) 1 $ take 3 revSortedFreq
    let resultTopThreeLeastFreq = foldr ((*) . fst) 1 $ take 3 sortedFreq

    putStrLn $
        "Top 3 most frequent: " ++ show resultTopThreeMostFreq
        ++ "\nTop 3 least frequent: " ++ show resultTopThreeLeastFreq

