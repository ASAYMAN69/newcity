import Image from 'next/image';
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { Section, SectionHeader } from './layout/section';
import { StarRow } from './cards/shared';

const reviews = [
  {
    name: 'Amina Ahmed',
    role: 'Moved to Dhaka',
    avatar: '/images/avatars/review-1.webp',
    rating: 5,
    quote: 'New City made our move to Dhaka seamless. The local assistant was incredibly helpful, and we found the perfect apartment within a week. Highly recommended!',
  },
  {
    name: 'Rahim Khan',
    role: 'Student in Chittagong',
    avatar: '/images/avatars/review-2.webp',
    rating: 5,
    quote: 'As a student, finding a good tutor and affordable books was crucial. The Student Support section was a lifesaver. I found an amazing physics tutor near my university.',
  },
  {
    name: 'The Rahman Family',
    role: 'Relocated to Sylhet',
    avatar: '/images/avatars/review-3.webp',
    rating: 4,
    quote: "Finding a caterer that suited our family's taste was so easy with New City. The daily meals are delicious and feel just like home-cooked food. It saved us so much time!",
  },
];

export function CustomerReviews() {
  return (
    <Section id="reviews" spacing="md">
        <SectionHeader
          title="What Our Clients Say"
          description="Real stories from people who have used New City to start their new lives."
        />

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {reviews.map((review, index) => (
            <Card key={index} className="flex flex-col justify-between transition-colors duration-motion-fast ease-expo hover:border-primary">
              <CardContent className="p-6 text-base leading-relaxed text-foreground/85">
                <blockquote><p>&ldquo;{review.quote}&rdquo;</p></blockquote>
              </CardContent>
              <CardHeader className="p-6 pt-0 mt-auto">
                <div className="flex items-center gap-4">
                  <div className="relative w-14 h-14 rounded-full overflow-hidden">
                    <Image
                      src={review.avatar}
                      alt={`Avatar of ${review.name}`}
                      fill
                      className="object-cover"
                      data-ai-hint="person avatar"
                    />
                  </div>
                  <div>
                    <p className="font-bold text-lg">{review.name}</p>
                    <p className="text-sm text-muted-foreground">{review.role}</p>
                     <StarRow rating={review.rating} />
                  </div>
                </div>
              </CardHeader>
            </Card>
          ))}
        </div>
    </Section>
  );
}
