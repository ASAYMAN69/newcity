'use client';

import Image from 'next/image';
import Link from 'next/link';
import type { Assistant } from '@/lib/data';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Button } from './ui/button';
import { MapPin, Star, ArrowRight } from 'lucide-react';
import { placeholderImages } from '@/lib/data';

type AssistantCardProps = {
  assistant: Assistant;
};

export function AssistantCard({ assistant }: AssistantCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `assistant-${assistant.id}`);

  return (
    <Link href={`/assistant/${assistant.id}`} className="block group rounded-xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background">
      <Card className="overflow-hidden shadow-sm transition-all duration-300 ease-in-out group-hover:shadow-xl motion-safe:group-hover:-translate-y-1 motion-reduce:transform-none flex flex-col h-full text-center">
        <CardHeader>
          <div className="relative w-32 h-32 mx-auto rounded-full overflow-hidden border-4 border-primary/20">
            <Image
              src={placeholder?.imageUrl || `https://picsum.photos/seed/a${assistant.id}/400/400`}
              alt={`Portrait of ${assistant.name}`}
              fill
              className="object-cover transition-transform duration-500 motion-safe:group-hover:scale-105 motion-reduce:transform-none"
              data-ai-hint={placeholder?.imageHint || 'person portrait'}
            />
          </div>
          <CardTitle className="mt-4">{assistant.name}</CardTitle>
          <CardDescription className="flex items-center justify-center gap-1 text-muted-foreground">
            <MapPin aria-hidden="true" className="h-4 w-4" />
            {assistant.location}
          </CardDescription>
        </CardHeader>
        <CardContent className="flex-grow">
          <div className="flex justify-center items-center gap-2 mb-2">
              <Star aria-hidden="true" className="h-5 w-5 fill-amber-500 text-amber-500" />
              <span className="font-bold text-lg">{assistant.rating.toFixed(1)}</span>
          </div>
          <p className="text-xl font-semibold">৳{assistant.rate}/hr</p>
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
