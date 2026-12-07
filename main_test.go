package main

import (
	"reflect"
	"testing"
)

func TestSortListAscending(t *testing.T) {
	items := []string{"slytherin", "gryffindor", "hufflepuff", "ravenclaw"}

	got := sortList(items, true)
	want := []string{"gryffindor", "hufflepuff", "ravenclaw", "slytherin"}

	if !reflect.DeepEqual(got, want) {
		t.Fatalf("sortList() = %v, want %v", got, want)
	}
}

func TestSortListDescending(t *testing.T) {
	items := []string{"gryffindor", "ravenclaw", "hufflepuff"}

	got := sortList(items, false)
	want := []string{"ravenclaw", "hufflepuff", "gryffindor"}

	if !reflect.DeepEqual(got, want) {
		t.Fatalf("sortList() = %v, want %v", got, want)
	}
}

func TestSortListDoesNotModifyInput(t *testing.T) {
	items := []string{"slytherin", "gryffindor"}
	original := append([]string(nil), items...)

	sortList(items, true)

	if !reflect.DeepEqual(items, original) {
		t.Fatalf("sortList() modified input: got %v, want %v", items, original)
	}
}

func TestRemoveDuplicatesFromList(t *testing.T) {
	items := []string{"gryffindor", "ravenclaw", "gryffindor", "hufflepuff", "ravenclaw"}

	got := removeDuplicatesFromList(items)
	want := []string{"gryffindor", "ravenclaw", "hufflepuff"}

	if !reflect.DeepEqual(got, want) {
		t.Fatalf("removeDuplicatesFromList() = %v, want %v", got, want)
	}
}

func TestRemoveDuplicatesFromEmptyList(t *testing.T) {
	got := removeDuplicatesFromList([]string{})

	if len(got) != 0 {
		t.Fatalf("removeDuplicatesFromList() = %v, want an empty list", got)
	}
}
