'use client';

import type { Tutor } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { MapPin, Star, ArrowRight } from 'lucide-react';
import { placeholderImages } from '@/lib/data';
import { EntityCardLink, ListingCard, AvatarFigure } from './cards/shared';

type TutorCardProps = {
  tutor: Tutor;
};

export function TutorCard({ tutor }: TutorCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `tutor-${tutor.id}`);

  return (
    <EntityCardLink href={`/student-support/tutors/${tutor.id}`}>
      <ListingCard className="text-center">
        <CardHeader>
          <AvatarFigure
            src={placeholder?.imageUrl || tutor.images[0]}
            alt={`Portrait of ${tutor.name}`}
            imageHint={placeholder?.imageHint || 'person studying'}
          />
          <CardTitle className="mt-4">{tutor.name}</CardTitle>
          <CardDescription className="flex items-center justify-center gap-1 text-muted-foreground">
            <MapPin aria-hidden="true" className="h-4 w-4" />
            {tutor.location}
          </CardDescription>
        </CardHeader>
        <CardContent className="flex-grow">
          <div className="flex justify-center items-center gap-2 mb-2">
              <Star aria-hidden="true" className="h-5 w-5 fill-accent text-accent" />
              <span className="font-bold text-lg">{tutor.rating.toFixed(1)}</span>
          </div>
          <p className="text-xl font-semibold">৳{tutor.rate.toLocaleString()}/month</p>
        </CardContent>
        <CardFooter>
          <Button variant="ghost" className="w-full text-primary group-hover:bg-secondary">
            View Details <ArrowRight aria-hidden="true" className="ml-2 h-4 w-4" />
          </Button>
        </CardFooter>
      </ListingCard>
    </EntityCardLink>
  );
}
