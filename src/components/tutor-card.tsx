'use client';

import Image from 'next/image';
import Link from 'next/link';
import type { Tutor } from '@/lib/data';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { MapPin, Star, ArrowRight } from 'lucide-react';
import { placeholderImages } from '@/lib/data';

type TutorCardProps = {
  tutor: Tutor;
};

export function TutorCard({ tutor }: TutorCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `tutor-${tutor.id}`);

  return (
    <Link href={`/student-support/tutors/${tutor.id}`} className="block group rounded-xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background">
      <Card className="overflow-hidden shadow-sm transition-all duration-300 ease-in-out group-hover:shadow-xl motion-safe:group-hover:-translate-y-1 motion-reduce:transform-none flex flex-col h-full text-center">
        <CardHeader>
          <div className="relative w-32 h-32 mx-auto rounded-full overflow-hidden border-4 border-primary/20">
            <Image
              src={placeholder?.imageUrl || `https://picsum.photos/seed/t${tutor.id}/400/400`}
              alt={`Portrait of ${tutor.name}`}
              fill
              className="object-cover transition-transform duration-500 motion-safe:group-hover:scale-105 motion-reduce:transform-none"
              data-ai-hint={placeholder?.imageHint || 'person studying'}
            />
          </div>
          <CardTitle className="mt-4">{tutor.name}</CardTitle>
          <CardDescription className="flex items-center justify-center gap-1 text-muted-foreground">
            <MapPin aria-hidden="true" className="h-4 w-4" />
            {tutor.location}
          </CardDescription>
        </CardHeader>
        <CardContent className="flex-grow">
          <div className="flex justify-center items-center gap-2 mb-2">
              <Star aria-hidden="true" className="h-5 w-5 fill-amber-500 text-amber-500" />
              <span className="font-bold text-lg">{tutor.rating.toFixed(1)}</span>
          </div>
          <p className="text-xl font-semibold">৳{tutor.rate.toLocaleString()}/month</p>
        </CardContent>
        <CardFooter>
          <Button variant="ghost" className="w-full text-primary group-hover:bg-accent/10">
            View Details <ArrowRight aria-hidden="true" className="ml-2 h-4 w-4" />
          </Button>
        </CardFooter>
      </Card>
    </Link>
  );
}
