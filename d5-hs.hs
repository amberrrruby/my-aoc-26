import Numeric (showOct)
import qualified Data.HashSet as HS

import Control.Monad.State.Strict

replaceChar from to
    = map (\ch -> if ch == from then to else ch)

fs =
    [ (*9)
    , (*5)
    , read . replaceChar '0' '3' . show
    , read . replaceChar '1' '9' . show
    , (`div` 3)
    , \x -> 10 * x + 5
    , \x -> 10 * x + 9
    , \x -> read $ showOct (x :: Int) ""
    , (`div` 10)
    ]

expand x = map (\f -> f x) fs

solve :: Int -> Int -> HS.HashSet Int
solve 3 curr = HS.singleton curr
solve picked curr =
    HS.unions
        [ solve (picked + 1) (f curr)
        | f <- fs
        ]

part1 :: IO ()
part1 = do
    print $ sum $ HS.toList $ solve 0 0

-----------------------------------

data SolveState = SolveState
    { visited :: HS.HashSet Int
    , obtained :: HS.HashSet Int
    }

-- type Solve alpha = State SolveState alpha
type Solve = State SolveState

solve2 :: Int -> Int -> Solve ()
solve2 prev curr = do
    vis <- gets visited

    if HS.member curr vis
        then pure ()

    else if curr >= 10000
        then modify $ \state ->
            state { obtained = HS.insert prev (obtained state) }

    else do
        modify $ \state -> state
            { visited = HS.insert curr (visited state)
            , obtained = HS.insert curr (obtained state)
            }

        mapM_ (\f -> solve2 curr (f curr)) fs


part2 :: IO ()
part2 = do
    let init = SolveState HS.empty HS.empty
    let final = execState (solve2 0 0) init
    print $ sum $ HS.toList $ obtained final
