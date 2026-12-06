let read_lines path =
    let ch = open_in path in
    let rec loop acc =
        match input_line ch with
        | line -> loop (line :: acc)
        | exception End_of_file -> close_in ch; List.rev acc
        | exception e -> close_in_noerr ch; raise e
    in loop []

let frequency_list_of numbers =
    let table = Hashtbl.create 512 in
    List.iter (fun x ->
        let freq = Hashtbl.find_opt table x
            |> Option.value ~default: 0 in
        Hashtbl.replace table x (freq + 1)
    ) numbers;
    Hashtbl.fold (fun k v acc -> (k, v) :: acc) table []

let () =
    let numbers = read_lines "d1-input.txt" |> List.map int_of_string in
    let freq_list = frequency_list_of numbers in
    let sorted_freq_list =
        List.sort (fun (_, f1) (_, f2) -> compare f1 f2) freq_list in
    let rev_sorted_freq_list = List.rev sorted_freq_list in
    let top_three_most_freq =
        let (mk1, _) :: (mk2, _) :: (mk3, _) :: _ = rev_sorted_freq_list in
        mk1 * mk2 * mk3 in
    let top_three_least_freq =
        let (lk1, _) :: (lk2, _) :: (lk3, _) :: _ = sorted_freq_list in
        lk1 * lk2 * lk3 in
    Printf.printf "top 3 most frequent: %d\n" top_three_most_freq;
    Printf.printf "top 3 least frequent: %d\n" top_three_least_freq

