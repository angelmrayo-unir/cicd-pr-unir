/*
License: Apache
Organization: UNIR
*/

package main

import (
	"fmt"
	"os"
	"sort"
	"strings"
)

const (
	DEFAULT_FILENAME   = "words.txt"
	DEFAULT_DUPLICATES = false
)

// sortList ordena una lista de palabras.
// ascending indica si el orden debe ser ascendente.
func sortList(items []string, ascending bool) []string {
	sortedItems := make([]string, len(items))
	copy(sortedItems, items)

	sort.Strings(sortedItems)

	if !ascending {
		sort.Sort(sort.Reverse(sort.StringSlice(sortedItems)))
	}

	return sortedItems
}

// removeDuplicatesFromList elimina los elementos duplicados
func removeDuplicatesFromList(items []string) []string {
	uniqueItems := make([]string, 0, len(items))
	seen := make(map[string]bool) 

	for _, item := range items {
		if !seen[item] {
			seen[item] = true
			uniqueItems = append(uniqueItems, item)
		}
	}

	return uniqueItems
}

func main() {
	if len(os.Args) != 3 {
		fmt.Println("Se debe indicar el fichero como primer argumento")
		fmt.Println("El segundo argumento indica si se quieren eliminar duplicados")
		os.Exit(1)
	}

	filename := os.Args[1]
	removeDuplicates := strings.ToLower(os.Args[2]) == "yes"

	fmt.Printf("Se leerán las palabras del fichero %s\n", filename)

	filePath := "./" + filename

	var wordList []string

	content, err := os.ReadFile(filePath)

	if err != nil {
		fmt.Printf("El fichero %s no existe\n", filename)
		wordList = []string{
			"ravenclaw",
			"gryffindor",
			"slytherin",
			"hufflepuff",
		}
	} else {
		lines := strings.Split(string(content), "\n")

		for _, line := range lines {
			wordList = append(wordList, strings.TrimSpace(line))
		}
	}

	if removeDuplicates {
		wordList = removeDuplicatesFromList(wordList)
	}

	wordList = sortList(wordList, true)

	fmt.Println(wordList)
}
