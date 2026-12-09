'use client';

import React, { useState, useMemo } from 'react';
import { tutors as allTutors } from '@/lib/data';
import { TutorCard } from './tutor-card';
import { Input } from './ui/input';
import { FilterBar, EmptyState } from './layout/filter-bar';
import { Search } from 'lucide-react';

export function TutorList() {
  const [searchTerm, setSearchTerm] = useState('');

  const processedTutors = useMemo(() => {
    return allTutors
      .filter(tutor =>
        tutor.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        tutor.location.toLowerCase().includes(searchTerm.toLowerCase()) ||
        tutor.subjects.some(s => s.toLowerCase().includes(searchTerm.toLowerCase()))
      );
  }, [searchTerm]);

  return (
    <section id="tutors" className="w-full scroll-mt-24">
      <FilterBar>
        <div className="relative w-full md:max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 h-5 w-5 text-muted-foreground" />
          <Input
            type="text"
            placeholder="Search by name, subject, or location"
            className="pl-10"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </FilterBar>

      {processedTutors.length > 0 ? (
         <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-8">
          {processedTutors.map((tutor) => (
            <TutorCard key={tutor.id} tutor={tutor} />
          ))}
        </div>
      ) : (
        <EmptyState>No tutors found for your search.</EmptyState>
      )}
    </section>
  );
}

    