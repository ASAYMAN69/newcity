import { Card, CardContent } from '@/components/ui/card';
import { Section, SectionHeader } from './layout/section';
import { Button } from '@/components/ui/button';
import { Award, Building, Users, Mail } from 'lucide-react';

export function CompanyPortfolio() {
  const achievements = [
    {
      icon: Users,
      value: '10,000+',
      label: 'Happy Clients',
    },
    {
      icon: Building,
      value: '5 Cities',
      label: 'Across the Nation',
    },
    {
      icon: Award,
      value: 'Top Rated',
      label: 'Relocation Service 2024',
    },
  ];

  return (
    <Section id="portfolio" tier="inset" spacing="md">
        <SectionHeader
          title="About New City"
          description="New City was founded with a simple mission: to make relocating to a new city as seamless and stress-free as possible. We connect you with trusted local services, from housing to expert assistance, ensuring you feel at home from day one."
        />
        
        <div className="mb-16 grid grid-cols-1 gap-8 md:grid-cols-3">
          {achievements.map((item, index) => (
            <Card key={index} className="text-center transition-colors duration-motion-fast ease-expo hover:border-primary">
              <CardContent className="p-6 flex flex-col items-center">
                <item.icon aria-hidden="true" className="mb-4 h-12 w-12 text-primary" />
                <p className="text-3xl font-bold">{item.value}</p>
                <p className="text-muted-foreground">{item.label}</p>
              </CardContent>
            </Card>
          ))}
        </div>

        <div className="text-center">
          <h3 className="text-2xl font-semibold mb-2">Have Questions?</h3>
          <p className="text-muted-foreground mb-6">Our team is here to help you with your next big move.</p>
          <Button size="lg" asChild>
            <a href="mailto:contact@newcity.com">
              <Mail className="mr-2 h-5 w-5" />
              Contact Us
            </a>
          </Button>
        </div>
    </Section>
  );
}
