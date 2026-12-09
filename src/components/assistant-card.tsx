'use client';

import type { Assistant } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { MapPin, Star, ArrowRight } from 'lucide-react';
import { placeholderImages } from '@/lib/data';
import { EntityCardLink, ListingCard, AvatarFigure } from './cards/shared';

type AssistantCardProps = {
  assistant: Assistant;
};

export function AssistantCard({ assistant }: AssistantCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `assistant-${assistant.id}`);

  return (
    <EntityCardLink href={`/assistant/${assistant.id}`}>
      <ListingCard className="text-center">
        <CardHeader>
          <AvatarFigure
            src={placeholder?.imageUrl || assistant.images[0]}
            alt={`Portrait of ${assistant.name}`}
            imageHint={placeholder?.imageHint || 'person portrait'}
          />
          <CardTitle className="mt-4">{assistant.name}</CardTitle>
          <CardDescription className="flex items-center justify-center gap-1 text-muted-foreground">
            <MapPin aria-hidden="true" className="h-4 w-4" />
            {assistant.location}
          </CardDescription>
        </CardHeader>
        <CardContent className="flex-grow">
          <div className="flex justify-center items-center gap-2 mb-2">
              <Star aria-hidden="true" className="h-5 w-5 fill-accent text-accent" />
              <span className="font-bold text-lg">{assistant.rating.toFixed(1)}</span>
          </div>
          <p className="text-xl font-semibold">৳{assistant.rate}/hr</p>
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
