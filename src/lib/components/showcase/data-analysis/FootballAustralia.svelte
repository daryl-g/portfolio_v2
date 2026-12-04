<script lang="ts">
	const mutedDivider: {
		startColor: string;
		middleColor: string;
		endColor: string;
	} = {
		startColor: '#c0c0c01a',
		middleColor: '#c0c0c01a',
		endColor: '#c0c0c01a'
	};

	// Custom component
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander header={'Football Australia'} bgColour={'#10523c'} headerColour={'#feb81c'}>
	<div class="football-australia-thingy project-thingies">
		<section class="football-australia-artifacts project-artifacts">
			<img
				src="https://dgouilard5.wordpress.com/wp-content/uploads/2026/11/football_australia_project.png"
				alt="A LinkedIn post from Liam Cody summarising Football Australia's preparation in the run up to the 2026 World Cup"
			/>
		</section>
		<div class="football-australia-contents project-contents">
			<section class="collaborators">
				<h2 class="collaborators-header">Collaborators</h2>
				<ul class="collaborators-list">
					<li>
						<a
							href="https://www.linkedin.com/in/liam-cody-75115042/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Liam Cody, General Manager of Football Analysis, Data & Insights
						</a>
					</li>
					<li>
						<a
							href="https://www.linkedin.com/in/stephanabraham/"
							target="_blank"
							rel="noopener"
							referrerpolicy="no-referrer-when-downgrade"
						>
							• Stephan Abraham, Cloud Platform Engineer
						</a>
					</li>
				</ul>
			</section>
			<section class="background">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="background-header">Background</h2>
				<p>
					In 2024, I was offered the opportunity to assist Football Australia's Data & Insights
					department during a transition period and in the run-up to the 2026 AFC Women's Asian Cup
					and 2026 FIFA World Cup. As one of the first on-board members of the department, I was
					tasked to assess and migrate existing in-house tools and projects while introducing new
					ideas to help the department catch up with the rest of football analytics industry.
				</p>
			</section>
			<section class="research">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="research-header">Deliverables</h2>
				<p>
					This was my first experience working for a top-level football organisation and a
					department that was looking to stay up-to-date with the latest technology and ideologies.
					As such, I spent weeks learning and listening to conference talks from football data
					practitioners from top European and US clubs on which tools to use on a tight budget and
					which ideas should be prioritised during the early stage of building a department.
				</p>
				<p>
					With the goal of assisting the men's (Socceroos) and women's (Matildas) national teams
					during their qualifying campaigns and, subsequently, the 2026 FIFA World Cup and 2026 AFC
					Women's Asian Cup respectively, I proposed the idea of building automated projects to
					reduce the workload of the Analysis team while also providing data to relevant
					stakeholders on a timely manner, which was accepted and executed shortly afterwards.
				</p>
				<p>
					Many existing projects were migrated to Python to assist with automation and deploy into
					an automated production pipeline without compromising on its original purpose. A
					centralised platform was also developed using Streamlit to house existing and future
					projects in one place for easier maintenance and accessibility to all staff. New tools
					were also developed to assist with monitoring minutes played by players in the national
					pool and finding untracked players based abroad.
				</p>
				<p>
					The first stage of automation was also considered, with projects deployed onto GitHub
					Actions as a temporary solution and concept for future automated projects. Open-source
					tools and applications were considered with the available budget in mind, including
					Kubernetes for deploying and monitoring automated projects, Grafana for maintenance, and
					Snowflake for data warehousing and dashboards deployment.
				</p>
			</section>
			<section class="effects">
				<Divider {...mutedDivider} thickness={'3px'} />
				<h2 class="effects-header">Effects</h2>
				<p>
					Within six months, plenty of early grounds were laid and opened rooms for future
					development of the Data & Insights department. This included the idea to automate many
					projects, which have seen more progress made and tools implemented afterwards.
				</p>
				<p>
					Many projects have gone on to contribute to the Socceroos' successful qualifying campaign
					that saw them became one of Asia's first six teams to qualify for the 2026 FIFA World Cup
					and, subsequently, finished second in the group stage and qualified for the knockout
					rounds. During the qualifying campaign and preparation period, new players were also found
					by the projects and made their debut for the main, under-23, and under-20 national teams.
				</p>
				<p>
					Such projects have also contributed to the Matildas' preparation for the 2026 AFC Women's
					Asian Cup on home grounds, where they finished as runners-up. Similar to the Socceroos,
					many new players were also found and went on to make their debut for the main and under-23
					national teams.
				</p>
			</section>
		</div>
	</div>
</Expander>
